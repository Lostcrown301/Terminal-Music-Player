# import vlc
# import yt_dlp
# import sqlite3
# from spotipy import Spotify
# from spotipy.oauth2 import SpotifyClientCredentials
# import time


# types = ['album', 'artist', 'track', 'playlist']

# search_query = input()
# print("Choose your type : ")
# print("\n 1 - album \n 2 - artist \n 3 - track \n 4 - playlist")
# type_ = int(input())

# results = sp.search(q = search_query, type = types[type_ - 1], limit = 1)

# print(results) # name id uri images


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
