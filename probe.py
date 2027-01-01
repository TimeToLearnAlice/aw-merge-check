"""The Network permission of GrapheneOS, taken away in the kernel map that Android itself uses."""
import os, re, subprocess, time, json, threading, traceback, http.server, math, struct, wave, io, urllib.request as U
V = os.environ["V"]; P = "net.activitywatch.android" + (".debug" if V == "fix" else ""); C = "com.android.chrome"
log = open("out/log.txt", "w")
def say(*a): print(*a, flush=True); print(*a, file=log, flush=True)
def adb(*a, t=60):
    try:
        r = subprocess.run(["adb", *a], capture_output=True, text=True, errors="replace", timeout=t); return (r.stdout + r.stderr).strip()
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


def screen(): return [d.get("text") or d.get("content-desc") for d in nodes() if d.get("text") or d.get("content-desc")][:25]
def state(): r = sh(f"su {UID} sh -c 'echo | nc -w 1 127.0.0.1 9'"); return "DENIED" if "not permitted" in r else "allowed" if "refused" in r else r[:80]
def see(n): shot(n); say(f"  [{n}] permission {state()} | port {port()} | front {front()} | process {sh('pidof ' + P) or 'GONE'} | texts {screen()}")
def port(): return "open" if ":5600 " in sh("netstat -ltn") or ":15E0 " in sh("cat /proc/net/tcp") else "closed"
def crash(): say("  crashes:", [l[-170:] for l in sh("logcat -d -b crash").splitlines() if re.search("Process:|signal|Exception|abort", l)][:6])
def launch(): sh(f"monkey -p {P} -c android.intent.category.LAUNCHER 1")
adb("root"); time.sleep(3); adb("wait-for-device"); API = sh("getprop ro.build.version.sdk"); say("api", API, V)
sh("settings put system screen_off_timeout 1800000; locksettings set-disabled true; settings put global hide_error_dialogs 1; cmd overlay enable com.android.internal.systemui.navbar.threebutton; settings put global heads_up_notifications_enabled 0; pm disable-user --user 0 com.google.android.gms")
adb("push", "perm", "/data/local/tmp/perm"); sh("chmod 755 /data/local/tmp/perm"); MAP = sh("find /sys/fs/bpf -name '*uid_permission_map*'").split(); say("map", MAP); MAP = MAP[0]
time.sleep(5); say(adb("install", "-g", f"apk/{V}.apk", t=180)[-100:]); time.sleep(20)  # the system writes the map itself after an install
UID = re.findall(r"(?:appId|userId)=(\d+)", sh(f"dumpsys package {P}"))[0]
def perm(w): sh("setenforce 0"); r = sh(f"/data/local/tmp/perm {MAP} {UID} {w}"); sh("setenforce 1"); say("  PERMISSION", w, "->", r)
def sock(): return sh(f"su {UID} sh -c 'echo | nc -w 1 127.0.0.1 5037'")
sh(f"appops set {P} GET_USAGE_STATS allow")
say("\n## installed with Network switched off, first start"); perm("deny"); say("  a socket as this user:", sock()[:120])
launch(); time.sleep(10)
for i in range(12):
    if "Onboarding" not in front(): break
    if find("^wait$"): tap("^wait$", wait=5)
    elif not tap("^(continue|finish|next)$"): break
time.sleep(15); see("1-denied"); crash()
if not sh("pidof " + P): launch(); time.sleep(12); see("1b-again"); crash()
say("  log:", [l[-200:] for l in sh("logcat -d -s RustInterface WebUI").splitlines() if re.search("Cannot open a socket|Socket probe|WebView received error", l)][:4])
say("## used for 25 s while denied, then back"); T = now(); sh("am start -a android.settings.SETTINGS"); time.sleep(25); launch(); time.sleep(8); see("2-back")
if V == "fix":
    say("## the button"); tap("^open app settings$", wait=4); see("3-settings"); perm("allow"); sh("input keyevent KEYCODE_BACK"); t = time.time()
else:
    say("## allowed in Settings, then back to the app"); sh(f"am start -a android.settings.APPLICATION_DETAILS_SETTINGS -d package:{P}"); time.sleep(3); perm("allow"); launch()
for s in (5, 12): time.sleep(s); see(f"4-allowed-{s}")
K[0] = key(); adb("forward", "tcp:15600", "tcp:5600"); say("  api", api("buckets/", raw=True), "denied-time events:")
try:
    for b in api("buckets/"):
        for e in events(b, T): say("    ", b, e[0], e[1], str(e[2])[:90])
except Exception as e: say("   ", repr(e)[:100])
say("## switched off again (the system kills the app), dark, large text"); sh(f"am force-stop {P}"); perm("deny"); sh("cmd uimode night yes"); launch(); time.sleep(15); see("5-dark")
if V == "fix":
    sh("settings put system font_scale 2.0; settings put system accelerometer_rotation 0; settings put system user_rotation 1"); time.sleep(8); see("6-landscape-large"); sh("input swipe 1000 800 1000 200 300"); time.sleep(1); see("6b-scrolled")
    sh("settings put system font_scale 1.0; settings put system user_rotation 0"); time.sleep(5)
    say("## allowed while the app stays in front"); perm("allow"); time.sleep(15); see("7-in-front")
if V == "fix":
    say("## dark: notice, Home in the menu, allowed there, Activity in the menu"); sh(f"am force-stop {P}"); perm("deny"); launch(); time.sleep(12)
    def drawer(): sh("input swipe 2 1200 800 1200 250"); time.sleep(2)
    drawer(); see("9-drawer"); tap("^home$", wait=3); see("9-home"); drawer(); tap("^activity$", wait=8); see("9-notice-after-home")
    drawer(); tap("^home$", wait=3); perm("allow"); drawer(); tap("^activity$", wait=20); see("9-allowed-at-home")
say("## killed, allowed, started"); sh(f"am force-stop {P}"); perm("allow"); launch(); time.sleep(20); see("8-restarted"); crash()
