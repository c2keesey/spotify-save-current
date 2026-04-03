"""
Save the currently playing Spotify track to your library.

One-key shortcut to like songs — bind to a keyboard shortcut via
macOS Automator, sxhkd, or any hotkey daemon.
"""

import os
from pathlib import Path

import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

# Load .env from the same directory as this script
load_dotenv(Path(__file__).parent / ".env")

SCOPES = "user-read-currently-playing user-library-modify user-library-read"
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://127.0.0.1:8888/callback")
CACHE_PATH = Path(__file__).parent / ".spotify_cache"
RESULT_FILE = "/tmp/spotify_save_result.txt"


def get_spotify_client():
    auth = SpotifyOAuth(
        client_id=os.environ["SPOTIFY_CLIENT_ID"],
        client_secret=os.environ["SPOTIFY_CLIENT_SECRET"],
        redirect_uri=REDIRECT_URI,
        scope=SCOPES,
        cache_path=str(CACHE_PATH),
    )
    return spotipy.Spotify(auth_manager=auth)


def save_current_track():
    sp = get_spotify_client()

    try:
        current = sp.current_user_playing_track()

        if current is None:
            title = "No Track Playing"
            message = "Nothing is playing right now."
        else:
            track = current["item"]
            track_id = track["id"]
            artist = track["artists"][0]["name"]
            song = track["name"]

            if sp.current_user_saved_tracks_contains([track_id])[0]:
                title = "Already in your library"
                message = f"{song} by {artist}"
            else:
                sp.current_user_saved_tracks_add([track_id])
                title = f"Saved: {song}"
                message = f"by {artist} — added to library"
    except Exception as e:
        title = "Error"
        message = str(e)

    # Write result for shell scripts / notifications
    with open(RESULT_FILE, "w") as f:
        f.write(f"{title}\n{message}")

    print(f"{title}\n{message}")
    return title, message


if __name__ == "__main__":
    save_current_track()
