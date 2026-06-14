import vlc
import yt_dlp
import mysql.connector
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import time
from dotenv import load_dotenv
import os

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('HOST'),
    'user': os.getenv('USER'),
    'password': os.getenv('PASSWORD'),
    'database': os.getenv('DATABASE')
}

client_credentials_manager = SpotifyClientCredentials(
    client_id=os.getenv("CLIENT_ID"),
    client_secret=os.getenv("CLIENT_SECRET")
)



sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# def search_song(sp, song_name, limit=5):
#     results = sp.search(q=song_name, type='track', limit=limit)
#     tracks = results['tracks']['items']

#     if not tracks:
#         print("No results found.")
#         return

#     print(f"Top {len(tracks)} results for '{song_name}':\n")
    
#     for idx, track in enumerate(tracks, start=1):
#         track_name = track['name']
#         artists = ", ".join([artist['name'] for artist in track['artists']])
#         album = track['album']['name']
#         preview = track['preview_url'] or "No preview available"
#         print(f"{idx}. {track_name} by {artists}")
#         print(f"   Album: {album}")
#         print(f"   Preview: {preview}\n")


def connect_db():
    return mysql.connector.connect(**DB_CONFIG)


def get_song_from_db(name):
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM songs WHERE name LIKE %s", (f"%{name}%",))
    result = cursor.fetchone()
    conn.close()
    return result


def add_song_to_db(name, artist, album, spotify_url, youtube_url):
    conn = connect_db()
    cursor = conn.cursor()
    query = """
        INSERT IGNORE INTO songs (name, artist, album, spotify_url, youtube_url)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (name, artist, album, spotify_url, youtube_url))
    conn.commit()
    conn.close()


def fetch_spotify_metadata(song_name):
    results = sp.search(q=song_name, limit=1)
    if not results['tracks']['items']:
        return None
    track = results['tracks']['items'][0]
    return {
        "name": track["name"],
        "artist": track["artists"][0]["name"],
        "album": track["album"]["name"],
        "spotify_url": track["external_urls"]["spotify"]
    }


def find_youtube_audio(query):
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'default_search': 'ytsearch1',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(query, download=False)
        if 'entries' in info:
            info = info['entries'][0]
        return info['url'], info.get('title', query)


def play_stream(youtube_url):
    print("Streaming audio directly from YouTube...")
    instance = vlc.Instance()
    player = instance.media_player_new()
    media = instance.media_new(youtube_url)
    player.set_media(media)
    player.play()

    try:
        while True:
            time.sleep(1)
            if player.get_state() == vlc.State.Ended:
                print(" Playback finished.")
                break
    except KeyboardInterrupt:
        print("\nStopped manually.")
        player.stop()


def main():
    print(" Welcome to the MySQL-powered Music Streamer ")
    print(sp.me())
    while True:
        query = input("\nEnter song name (or 'exit'): ").strip()
        if query.lower() == "exit":
            print(" Goodbye!")
            break

        record = get_song_from_db(query)
        if record:
            print(f" Found in database: {record['name']} by {record['artist']}")
            youtube_url = record['youtube_url']
        else:
            meta = fetch_spotify_metadata(query)
            if not meta:
                print(" Song not found on Spotify.")
                continue
            print(f" Found on Spotify: {meta['name']} - {meta['artist']}")

            youtube_url, title = find_youtube_audio(f"{meta['name']} {meta['artist']}")
            print(f" Found on YouTube: {title}")

            add_song_to_db(meta['name'], meta['artist'], meta['album'], meta['spotify_url'], youtube_url)

        play_stream(youtube_url)

if __name__ == "__main__":
    main()