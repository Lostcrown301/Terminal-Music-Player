# 🎵 Music Streamer (Python)

A terminal-based music streaming app that searches for songs via the **Spotify API**, finds audio on **YouTube**, and streams it directly using **VLC** — no downloads required. Song metadata is cached in a **MySQL** database to speed up repeated plays.

---

## ✨ Features

- 🔍 Search any song by name
- 🎧 Stream audio directly from YouTube (no download)
- 📀 Fetch rich metadata (artist, album, Spotify URL) via Spotify API
- 🗄️ Cache songs in MySQL — instant playback on repeat searches
- ⌨️ Simple CLI interface

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `spotipy` | Spotify Web API wrapper |
| `yt-dlp` | Extract YouTube audio stream URL |
| `python-vlc` | Stream and play audio |
| `mysql-connector-python` | MySQL database integration |
| `python-dotenv` | Load secrets from `.env` |

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Lostcrown301/Terminal-Music-Player.git
cd music-player-python
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory (use `.env.example` as a template):

```env
# Spotify API credentials (https://developer.spotify.com/dashboard)
CLIENT_ID=your_spotify_client_id
CLIENT_SECRET=your_spotify_client_secret

# MySQL database credentials
HOST=localhost
USER=your_mysql_username
PASSWORD=your_mysql_password
DATABASE=your_database_name
```

> ⚠️ **Never commit your `.env` file.** It is already listed in `.gitignore`.

### 5. Set up the MySQL database

Run the following SQL to create the required table:

```sql
CREATE DATABASE IF NOT EXISTS music_player;
USE music_player;

CREATE TABLE IF NOT EXISTS songs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    artist VARCHAR(255),
    album VARCHAR(255),
    spotify_url TEXT,
    youtube_url TEXT,
    UNIQUE KEY unique_name (name)
);
```

### 6. Install VLC

Make sure [VLC media player](https://www.videolan.org/vlc/) is installed on your system and accessible in your PATH.

---

## ▶️ Usage

```bash
python app.py
```

You'll be greeted with a prompt:

```
 Welcome to the MySQL-powered Music Streamer
Enter song name (or 'exit'): Blinding Lights
```

- Type a song name and press **Enter** to stream it.
- Type `exit` to quit.

---

## 📁 Project Structure

```
music-player-python/
├── app.py            # Main application logic
├── searching.py      # (WIP) Experimental search module
├── requirements.txt  # Python dependencies
├── .env              # Secret keys (not committed)
├── .env.example      # Template for environment variables
├── .gitignore        # Files excluded from git
└── README.md         # This file
```

---

## 🔐 Getting API Keys

### Spotify
1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app
3. Copy the **Client ID** and **Client Secret**

---

## 📋 Requirements

- Python 3.8+
- VLC media player installed
- MySQL server running
- Active internet connection

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
