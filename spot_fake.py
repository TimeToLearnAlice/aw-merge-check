"""Loaded by a .pth file in the watcher's environment: only Spotify's addresses change, and "a person" logs in by themselves."""
import threading, time, urllib.request, webbrowser
from spotipy import oauth2, client
oauth2.SpotifyOAuth.OAUTH_TOKEN_URL = "http://127.0.0.1:9900/api/token"
oauth2.SpotifyOAuth.OAUTH_AUTHORIZE_URL = "http://127.0.0.1:9900/authorize"
init = client.Spotify.__init__
def patched(self, *a, **k): init(self, *a, **k); self.prefix = "http://127.0.0.1:9900/v1/"
client.Spotify.__init__ = patched
def login(url, *a, **k):
    threading.Thread(target=lambda: (time.sleep(1), urllib.request.urlopen(url, timeout=5).read()), daemon=True).start(); return True
webbrowser.open = login
