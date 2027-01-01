"""Weeks without opening ActivityWatch: the clock moves a day at a time, with the phone used every day."""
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


MODE = os.environ["MODE"]; DAY = 86400
adb("root"); time.sleep(3); adb("wait-for-device"); API = sh("getprop ro.build.version.sdk"); say("api", API, V, MODE)
def prefs(): sh("settings put global auto_time 0; settings put global auto_time_zone 0; settings put system screen_off_timeout 1800000; locksettings set-disabled true; settings put global hide_error_dialogs 1; settings put global heads_up_notifications_enabled 0; pm disable-user --user 0 com.google.android.gms; cmd overlay enable com.android.internal.systemui.navbar.threebutton")
prefs(); time.sleep(4); say(adb("install", "-g", f"apk/{V}.apk", t=180)[-60:]); sh(f"appops set {P} GET_USAGE_STATS allow"); time.sleep(3)
def launch(): sh(f"monkey -p {P} -c android.intent.category.LAUNCHER 1")
def date(): return sh("date '+%m-%d %H:%M'")
def files(): return [time.strftime("%m-%d", time.gmtime(int(x) / 1000)) for x in sorted(sh("ls /data/system_ce/0/usagestats/daily /data/system/usagestats/0/daily 2>/dev/null").split()) if x.isdigit()]
def use(s=10): sh("am start -a android.settings.SETTINGS"); time.sleep(s); sh("input keyevent KEYCODE_HOME"); time.sleep(2)
def jump(days):
    """The phone is switched off and comes up `days` later: only then does Android leave its usage history where it is."""
    sh("dumpsys usagestats flush"); time.sleep(1); t = int(now() + days * DAY)
    sh("setprop sys.boot_completed 0; stop", t=30); time.sleep(3); sh(f"date -u @{t}"); sh("start")
    for _ in range(60):
        if sh("getprop sys.boot_completed") == "1": break
        time.sleep(2)
    time.sleep(9); sh("input keyevent KEYCODE_WAKEUP; wm dismiss-keyguard"); time.sleep(1)
def status(): return f"process {sh('pidof ' + P) or '-'} | stopped {re.findall(r'stopped=(true|false)', sh('dumpsys package ' + P))[:1]} | hibernating {sh('cmd app_hibernation get-state ' + P)[-40:]!r} | usage access {sh('appops get ' + P + ' GET_USAGE_STATS')[:60]!r} | bucket {sh('am get-standby-bucket ' + P)}"
def read(title):
    say("\n##", title, "|", date(), "|", status()); say("  history files Android keeps:", files())
    for _ in range(25):
        K[0] = key(); adb("forward", "tcp:15600", "tcp:5600")
        if api("buckets/", raw=True) == 200: break
        time.sleep(2)
    else: say("  no server:", api("buckets/", raw=True)); return
    for b in api("buckets/"):
        ev = api(f"buckets/{b}/events?limit=-1"); by = {}
        for e in ev: k = e["timestamp"][5:10]; n, s = by.get(k, (0, 0)); by[k] = (n + 1, round(s + e["duration"], 1))
        say("  ", b, dict(sorted(by.items())))
        for e in sorted(ev, key=lambda e: -e["duration"])[:3]:
            if e["duration"] > 120: say("      long:", e["timestamp"][5:19], round(e["duration"] / 3600, 2), "h", str(e["data"])[:110])
launch(); time.sleep(10)
for i in range(12):
    if "Onboarding" not in front(): break
    if find("^wait$"): tap("^wait$", wait=5)
    elif not tap("^(continue|finish|next)$"): break

time.sleep(8); use(); launch(); time.sleep(8); sh("input keyevent KEYCODE_HOME"); time.sleep(18)
def st(t):
    al = len(re.findall(r"tag=.*activitywatch.*LOG_DATA", sh("dumpsys alarm"))); jobs = len(re.findall(r"JOB #.*activitywatch", sh("dumpsys jobscheduler")))
    say(f"\n## {t} | version {re.findall(r'versionName=(\S+)', sh('dumpsys package ' + P))[:1]} | process {sh('pidof ' + P) or 'GONE'} | port {port()} | service {'running' if 'BackgroundService' in sh('dumpsys activity services ' + P) else 'GONE'} | alarm lines {al} | jobs {jobs} | stopped {re.findall(r'stopped=(true|false)', sh('dumpsys package ' + P))[:1]}")
    say("   alarms:", [l.strip()[:150] for l in sh("dumpsys alarm | grep -i activitywatch").splitlines()][:6])
def port(): return "open" if ":5600 " in sh("netstat -ltn") or ":15E0 " in sh("cat /proc/net/tcp /proc/net/tcp6") else "closed"

st("start"); K[0] = key(); adb("forward", "tcp:15600", "tcp:5600")
def stored():
    ev = api("buckets/aw-watcher-android_" + HOST + "/events?limit=-1") if HOST else []
    return len(ev), max((e["timestamp"][11:19] for e in ev), default="-")
HOST = ([b.split("aw-watcher-android_")[1] for b in api("buckets/") if b.startswith("aw-watcher-android_")] or [""])[0]
if not HOST: stored = lambda: (lambda ev: (len(ev), max((e["timestamp"][11:19] for e in ev), default="-")))(api("buckets/aw-watcher-android/events?limit=-1"))
if MODE == "hour-killed": sh(f"kill -9 $(pidof {P})"); time.sleep(5); st("process killed, as Android does when memory is short")
t0 = time.time(); last = None
while time.time() - t0 < 150 * 60:
    use(8); n = len(re.findall("running sendHeartbeats", sh("logcat -d -s AlarmReceiver"))); cur = (n, sh("pidof " + P) or "GONE")
    if cur != last: say(f"  {(time.time()-t0)/60:5.1f} min, now {sh('date +%H:%M:%S')}: alarm has run {n} times, process {cur[1]}"); last = cur
    if n >= 2: break
    time.sleep(50)
launch() if not sh("pidof " + P) else None; time.sleep(15)
try: say("  stored events, newest start:", stored())
except Exception as e: say("  ", repr(e)[:150])
say("  log:", [l[-130:] for l in sh("logcat -d | grep -E 'AlarmReceiver|SessionEventWatcher|EventParsing'").splitlines()][-14:]); open("out/logcat.txt", "w").write(adb("logcat", "-d", t=90))
