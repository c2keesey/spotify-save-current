# spotify-save-current

One-key shortcut to save the currently playing Spotify track to your library.

Bind `run.sh` to a keyboard shortcut and instantly like songs without switching windows.

## Setup

### 1. Create a Spotify App

Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard), create an app, and add `http://127.0.0.1:8888/callback` as a redirect URI.

### 2. Install

```bash
git clone https://github.com/c2keesey/spotify-save-current.git
cd spotify-save-current
cp .env.example .env
# Fill in your SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET
```

### 3. Authenticate

Run once to authorize your Spotify account:

```bash
uv run python save_current.py
```

A browser window will open — log in and grant access. The token is cached locally in `.spotify_cache`.

### 4. Bind to a Keyboard Shortcut

**macOS (Automator):**

1. Open Automator, create a new Quick Action
2. Set "Workflow receives" to "no input" in "any application"
3. Add a "Run Shell Script" action with the full path to `run.sh`
4. Save, then assign a shortcut in System Settings > Keyboard > Keyboard Shortcuts > Services

**Linux (sxhkd, etc.):**

```
# ~/.config/sxhkd/sxhkdrc
super + shift + s
    /path/to/spotify-save-current/run.sh
```

## Usage

Play a song in Spotify, hit your shortcut. You'll see a notification confirming the save.

## How It Works

The script uses the Spotify Web API to:
1. Check what's currently playing
2. Check if it's already in your library
3. Save it if not

That's it. One file, no framework.
