"""Chrome's own screens (#513), private tabs and the text about them (#535), a new API key (#516), a listener that reconnects (#534)."""
import os, re, subprocess, time, json, threading, traceback, http.server, math, struct, wave, io, urllib.request as U
P = "net.activitywatch.android.debug"; V = os.environ["V"]; C = "com.android.chrome"
log = open("out/log.txt", "w")
def say(*a): print(*a, flush=True); print(*a, file=log, flush=True)
def adb(*a, t=60):
    try:
        r = subprocess.run(["adb", *a], capture_output=True, text=True, timeout=t); return (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired: return "TIMEOUT"
def sh(c, t=60): return adb("shell", c, t=t)
def now(): return int(sh("date +%s%3N")) / 1000
def shot(n):
    with open(f"out/{n}.png", "wb") as f: subprocess.run(["adb", "exec-out", "screencap", "-p"], stdout=f, timeout=30)
def nodes():
    sh("uiautomator dump /sdcard/u.xml", t=40); x = sh("cat /sdcard/u.xml"); out = []
    for m in re.finditer(r"<node ([^>]*)>", x):
        d = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1])); b = list(map(int, re.findall(r"\d+", d.get("bounds", "")))); d["b"] = b; out.append(d)
    return out
def find(rx, ns=None):
    for d in ns or nodes():
        if any(re.search(rx, d.get(k, ""), re.I) for k in ("text", "content-desc", "resource-id")): return d
def tap(rx, tries=2, wait=1.5):
    for _ in range(tries):
        ns = nodes(); d = find(rx, ns)
        if d and len(d["b"]) == 4:
            b = d["b"]; sh(f"input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}"); time.sleep(wait); return True
        time.sleep(1)
    say("  NOT FOUND", rx, "| on screen:", [d.get("text") or d.get("content-desc") for d in ns if d.get("text") or d.get("content-desc")][:25]); return False
def front(): return (re.findall(r"(?:topResumedActivity|mResumedActivity).*? (\S+/\S+)", sh("dumpsys activity activities")) or ["?"])[0]
def key(): return (re.findall(r'(?m)^\s*api_key\s*=\s*["\'](.*?)["\']', sh(f"cat /data/data/{P}/files/config.toml")) or [""])[0]
K = [""]
def api(p, raw=False):
    q = U.Request("http://127.0.0.1:15600/api/0/" + p, headers={"Authorization": "Bearer " + K[0]})
    try:
        with U.urlopen(q, timeout=30) as r: return r.status if raw else json.loads(r.read())
    except urllib.error.HTTPError as e:
        if raw: return e.code
        raise
    except Exception as e:
        if raw: return repr(e)[:80]
        raise
import datetime as D, urllib.error
def events(b, since):
    try: ev = api(f"buckets/{b}/events?limit=200")
    except Exception as e: return [("no bucket", str(e)[:60])]
    r = []
    for e in reversed(ev):
        t = D.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp()
        if t + e["duration"] >= since - 1: r.append((round(t - since, 1), round(t - since + e["duration"], 1), e["data"]))
    return r

def wav():
    b = io.BytesIO(); w = wave.open(b, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
    w.writeframes(b"".join(struct.pack("<h", int(6000 * math.sin(i * .35))) for i in range(8000 * 200))); w.close(); return b.getvalue()
WAV = wav()
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s, *a): pass
    def do_GET(s):
        if s.path.startswith("/t.wav"): b, t = WAV, "audio/wav"
        else:
            n = s.path.strip("/") or "x"; t = "text/html"
            b = (f"<title>page {n}</title><body style='height:300vh;font-size:60px'>page {n}" + ("<audio id=a src=/t.wav loop></audio><script>onclick=()=>a.paused?a.play():a.pause();a.onplay=a.onpause=()=>document.title='song '+(a.paused?'paused':'playing')</script>" if n == "song" else "")).encode()
        s.send_response(200); s.send_header("Content-Type", t); s.send_header("Content-Length", str(len(b))); s.end_headers()
        try: s.wfile.write(b)
        except OSError: pass
threading.Thread(target=http.server.ThreadingHTTPServer(("0.0.0.0", 8000), H).serve_forever, daemon=True).start()
def go(n): sh(f"am start -a android.intent.action.VIEW -d http://10.0.2.2:8000/{n} -p {C}")

def part(f):
    say("\n#####", f.__name__, V)
    try: f()
    except Exception: say("PART FAILED", traceback.format_exc())

adb("root"); time.sleep(3); adb("wait-for-device"); API = sh("getprop ro.build.version.sdk"); say("api", API, "chrome", re.findall(r"versionName=(\S+)", sh(f"dumpsys package {C}"))[:1])
sh("settings put system screen_off_timeout 1800000; locksettings set-disabled true; settings put global hide_error_dialogs 1; cmd overlay enable com.android.internal.systemui.navbar.threebutton")
sh(f"am set-debug-app --persistent {C}; echo 'chrome --disable-fre --no-first-run --no-default-browser-check' > /data/local/tmp/chrome-command-line; chmod 644 /data/local/tmp/chrome-command-line")
say(adb("install", "-g", f"apk/{V}.apk", t=180)[-100:])

def dialog():
    """The text before the accessibility permission, as somebody new sees it, normal and largest."""
    for scale in ("1.0", "2.0" if int(API) >= 34 else "1.3"):
        sh(f"am force-stop {P}; settings put system font_scale {scale}"); time.sleep(2)
        sh(f"am start -n {P}/net.activitywatch.android.MainActivity"); time.sleep(9)
        for _ in range(6):
            if find("btnGrantAccessibilityPermission"): break
            if not tap("^(continue|next)$"): break
        if not find("btnGrantAccessibilityPermission"): sh("input swipe 540 1700 540 700 300"); time.sleep(1)
        tap("btnGrantAccessibilityPermission"); ns = nodes(); shot(f"dialog-{scale}-top")
        say("font", scale, "buttons", [(d["text"], d["b"]) for d in ns if re.search("^(agree|no thanks)$", d.get("text", ""), re.I)], "| text box", [d["b"] for d in ns if "Accessibility API" in d.get("text", "")])
        sh("input swipe 540 1500 540 500 300"); time.sleep(1); shot(f"dialog-{scale}-end"); tap("^no thanks$")
    sh("settings put system font_scale 1.0")

def setup():
    sh(f"am force-stop {P}; appops set {P} GET_USAGE_STATS allow; settings put secure enabled_accessibility_services {P}/net.activitywatch.android.watcher.WebWatcher; settings put secure accessibility_enabled 1")
    sh(f"am start -n {P}/net.activitywatch.android.MainActivity"); time.sleep(10); shot("app")
    for _ in range(5):
        if "Onboarding" not in front(): break
        tap("^(continue|finish)$")
    adb("forward", "tcp:15600", "tcp:5600"); K[0] = key()
    for _ in range(30):
        if api("buckets/", raw=True) == 200: break
        time.sleep(2)
    say("server", api("buckets/", raw=True), "key", bool(K[0]), "front", front())

def browser():
    """What is counted as time on a page while Chrome shows its own screens."""
    T = now(); m = lambda s: say(f"  {now()-T:6.1f}  {s}")
    go("one"); time.sleep(12); m("page one, 12 s"); shot("page")
    m("menu opens"); tap("more options"); time.sleep(6); m("menu closes"); sh("input keyevent KEYCODE_BACK"); time.sleep(6)
    m("menu, then Settings"); tap("more options"); tap("^settings$"); m("in " + front()); shot("settings"); time.sleep(20)
    m("back to the page"); sh("input keyevent KEYCODE_BACK"); time.sleep(10)
    m("menu, then Downloads"); tap("more options"); tap("^downloads$"); m("in " + front()); shot("downloads"); time.sleep(20)
    m("back to the page"); sh("input keyevent KEYCODE_BACK"); time.sleep(10)
    m("page two"); go("two"); time.sleep(10); m("home"); sh("input keyevent KEYCODE_HOME"); time.sleep(6)
    for e in events("aw-watcher-android-web", T): say("   web", e[0], "-", e[1], e[2].get("title"), e[2].get("url"))

def private():
    """An Incognito tab, then the way the text names to leave it out."""
    def secret(n):
        go("plain-" + n); time.sleep(5); tap("more options"); tap("new incognito tab"); time.sleep(3)
        tap("search or type|url_bar|search_box"); sh(f"input text 10.0.2.2:8000/secret-{n}"); sh("input keyevent KEYCODE_ENTER"); time.sleep(12); shot("incognito-" + n)
        sh("input keyevent KEYCODE_HOME"); time.sleep(5)
    T = now(); secret("before")
    for e in events("aw-watcher-android-web", T): say("   not paused:", e[0], "-", e[1], e[2].get("url"))
    sh(f"am start -n {P}/net.activitywatch.android.MainActivity"); time.sleep(6); sh("input swipe 2 1200 800 1200 250"); time.sleep(2); shot("menu")
    say("  the entry is in the menu:", tap("^pause web and media logging$")); shot("pause-question"); say("  confirmed:", tap("button1|^pause web and media logging$")); shot("paused")
    T = now(); secret("after")
    for e in events("aw-watcher-android-web", T): say("   paused:", e[0], "-", e[1], e[2].get("url"))
    say("   events while paused:", sum(e[0] > 0 for e in events("aw-watcher-android-web", T)))
    sh(f"am start -n {P}/net.activitywatch.android.MainActivity"); time.sleep(5); sh("input swipe 2 1200 800 1200 250"); time.sleep(2); say("  resumed:", tap("^resume"))

def media():
    """Music that is paused while the notification listener reconnects five times."""
    L = f"{P}/net.activitywatch.android.watcher.MediaWatcher"; sh(f"cmd notification allow_listener {L}"); time.sleep(4)
    T = now(); m = lambda s: say(f"  {now()-T:6.1f}  {s}")
    go("song"); time.sleep(6); sh("input tap 540 1200"); m("plays"); time.sleep(12); shot("song"); sh("input tap 540 1200"); m("paused"); time.sleep(5)
    say("  sessions:", re.findall(r"state=PlaybackState \{state=(\w+)", sh("dumpsys media_session")))
    for i in range(5): sh(f"cmd notification disallow_listener {L}"); time.sleep(2); sh(f"cmd notification allow_listener {L}"); time.sleep(3)
    m("reconnected five times"); sh("input tap 540 1200"); m("plays again"); time.sleep(10); sh("input tap 540 1200"); m("paused"); time.sleep(5)
    for e in events("aw-watcher-android-media", T): say("   media", e[0], "-", e[1], json.dumps(e[2])[:160])

def auth():
    """A new key: does the server take it, and is everything still recorded afterwards?"""
    before = {b: len(api(f"buckets/{b}/events?limit=-1")) for b in api("buckets/")}; pid = sh(f"pidof {P}")
    sh(f"am start -n {P}/net.activitywatch.android.AuthSettingsActivity"); time.sleep(4); shot("auth-1"); tap("regenerate key"); time.sleep(3); shot("auth-2")
    new = key(); say("  key changed", new != K[0]); K[0] = new; say("  server with the new key:", api("buckets/", raw=True))
    if find("restart activitywatch$"): say("  restart offered; tapped", tap("^restart activitywatch$"))
    else: say("  no restart offered; app swiped away"); sh("input keyevent KEYCODE_HOME"); sh(f"am start -n {P}/net.activitywatch.android.MainActivity")
    time.sleep(14); shot("auth-3"); say("  process", pid, "->", sh(f"pidof {P}"), "front", front(), "server with the new key:", api("buckets/", raw=True))
    try: say("  events before", before, "after", {b: len(api(f"buckets/{b}/events?limit=-1")) for b in api("buckets/")})
    except Exception as e: say("  reading failed", e); return
    T = now(); go("after-restart"); time.sleep(12); sh("input keyevent KEYCODE_HOME"); time.sleep(5)
    for e in events("aw-watcher-android-web", T): say("   web after the restart", e[0], "-", e[1], e[2].get("url"))

W = os.environ["PARTS"].split()
if "dialog" in W: part(dialog)
part(setup)
for f in (browser, private, media, auth):
    if f.__name__ in W: part(f)
say("crashes:", adb("logcat", "-d", "-b", "crash")[:3000] or "none"); open("out/logcat.txt", "w").write(adb("logcat", "-d", t=90))
