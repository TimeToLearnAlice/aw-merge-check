"""Stand-in for accounts.spotify.com and api.spotify.com. fake.py MODE LOG; faults start 8 s after the first song request."""
import json, sys, time, itertools, urllib.parse as u
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
mode, log = sys.argv[1], open(sys.argv[2], "a", buffering=1); TITLES = sys.argv[3].split("|")
n = itertools.count(1); tokens = {}; refresh = {}; first = [None]; refreshes = [0]
def note(kind, **k): log.write(json.dumps({"t": round(time.time(), 2), "k": kind, **k}) + "\n")
def since(): return time.time() - first[0] if first[0] else 0
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def out(self, code, body=None, **h):
        b = b"" if body is None else json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b)))
        for k, v in h.items(): self.send_header(k.replace("_", "-"), v)
        self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p = u.urlparse(self.path); q = dict(u.parse_qsl(p.query))
        if p.path == "/authorize":
            note("login", scope=q.get("scope"))
            a = {"error": "access_denied"} if mode == "denied" else {"code": "c%d" % next(n)}
            if "state" in q: a["state"] = q["state"]
            return self.out(302, Location=q["redirect_uri"] + "/?" + u.urlencode(a))
        first[0] = first[0] or time.time()
        tok = self.headers.get("Authorization", "")[7:]; s = since()
        born = tokens.get(tok)
        if born is None or (mode in ("access401", "revoked") and s > 8 and born < first[0] + 8):
            note("song", code=401); return self.out(401, {"error": {"status": 401, "message": "Invalid access token"}})
        if mode == "forbidden":
            note("song", code=403); return self.out(403, {"error": {"status": 403, "message": "User not registered in the Developer Dashboard"}})
        if mode == "down" and 8 < s < 16:
            note("song", code=503); return self.out(503, {"error": {"status": 503, "message": "Service unavailable"}})
        ad = mode == "ad" and 8 < s < 14
        note("song", code=200, ad=ad)
        k = int(s // 12) % len(TITLES); name = TITLES[k]
        item = {"type": "track", "name": name, "uri": "spotify:track:%d" % k, "artists": [{"name": "Band"}], "album": {"name": "Album"}, "popularity": 5}
        self.out(200, {"is_playing": True, "progress_ms": None if mode == "nullprogress" else int(s * 1000), "currently_playing_type": "ad" if ad else "track", "item": None if ad else item})
    def do_POST(self):
        q = dict(u.parse_qsl(self.rfile.read(int(self.headers["Content-Length"])).decode()))
        if mode == "badsecret":
            note("code", code=400); return self.out(400, {"error": "invalid_client", "error_description": "Invalid client secret"})
        if q["grant_type"] == "refresh_token":
            r = q["refresh_token"]
            if r not in refresh or (mode == "revoked" and since() > 8 and refresh[r] < first[0] + 8):
                note("refresh", code=400); return self.out(400, {"error": "invalid_grant", "error_description": "Refresh token revoked"})
            note("refresh", code=200)
        else: r = "r%d" % next(n); refresh[r] = time.time(); note("code")
        t = "t%d" % next(n); tokens[t] = time.time()
        self.out(200, {"access_token": t, "token_type": "Bearer", "expires_in": 64 if mode == "expire" else 3600, "refresh_token": r, "scope": "user-read-currently-playing"})
ThreadingHTTPServer(("127.0.0.1", 9900), H).serve_forever()
