import os, re, sqlite3, subprocess, time, glob, json, collections
def pkg(v): return "net.activitywatch.android" + (".debug" if v in ("fix", "master") else "")
GEST, LIVE = os.environ["GEST"] == "1", os.environ["LIVE"]
VERS = ["v0.12.1", "v0.14.3", "master", "fix"]

def adb(*a, t=60):
    try:
        r = subprocess.run(["adb", *a], capture_output=True, text=True, timeout=t)
        return (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        return "TIMEOUT"
def sh(c, t=60): return adb("shell", c, t=t)
def now(): return int(sh("date +%s%3N"))
marks = []
def mark(s): marks.append((now(), s)); print(marks[-1], flush=True)
def shot(n):
    with open(f"out/{n}.png", "wb") as f: subprocess.run(["adb", "exec-out", "screencap", "-p"], stdout=f, timeout=30)

adb("root"); time.sleep(3); adb("wait-for-device")
print(sh("getprop ro.build.version.release; id -u"))
sh("settings put system screen_off_timeout 1800000; settings put global stay_on_while_plugged_in 0; locksettings set-disabled true")
if GEST: print(sh("cmd overlay enable com.android.internal.systemui.navbar.gestural"))
else: print(sh("cmd overlay enable com.android.internal.systemui.navbar.threebutton"))
for b in ("brave",): print(adb("install", "-g", f"apk/{b}.apk", t=180)[-200:])
for p in ("com.android.chrome", "com.brave.browser"): sh(f"am set-debug-app --persistent {p}")
for f in ("chrome-command-line",): sh(f"echo 'chrome --disable-fre --no-first-run --no-default-browser-check' > /data/local/tmp/{f}; chmod 644 /data/local/tmp/{f}")

def install(v):
    print(v, adb("install", "-g", f"apk/{v}.apk", t=180)[-200:])
    print(sh(f"appops set {pkg(v)} GET_USAGE_STATS allow"))
def ingest(v):
    sh(f"am broadcast -a net.activitywatch.android.watcher.LOG_DATA -n {pkg(v)}/net.activitywatch.android.watcher.AlarmReceiver")

sh("""cat > /data/local/tmp/samp.sh <<'X'
while :; do echo "$(date +%s%3N) $(dumpsys power | grep -m1 mWakefulness=) $(dumpsys activity activities | grep -m1 -E 'topResumedActivity|mResumedActivity')"; sleep 0.3; done
X""")
samp = subprocess.Popen(["adb", "shell", "sh /data/local/tmp/samp.sh"], stdout=open("out/samples.txt", "w"))

def home():
    if GEST: sh("input swipe 540 2335 540 1100 120")
    else: sh("input keyevent KEYCODE_HOME")
    time.sleep(3)
def launch(p): sh(f"monkey -p {p} -c android.intent.category.LAUNCHER 1")
def url(p, u): sh(f"am start -a android.intent.action.VIEW -d '{u}' -p {p}")
def stay(s):
    e = time.time() + s
    while time.time() < e: sh("input swipe 540 1500 540 1100 300"); time.sleep(3)

if LIVE:
    install(LIVE); launch(pkg(LIVE)); time.sleep(12); shot("live"); ingest(LIVE); time.sleep(4)
home()
B, C, S = "com.brave.browser", "com.android.chrome", "com.android.settings"
T0 = now()
mark("brave first start"); launch(B); stay(12); shot("brave0")
mark("brave page"); url(B, "https://example.com/"); stay(35); shot("brave1")
mark("home"); home()
mark("brave from launcher"); launch(B); stay(20)
if LIVE: ingest(LIVE)
mark("recents, then back into brave")
sh("input keyevent KEYCODE_APP_SWITCH"); time.sleep(2); shot("recents"); sh("input tap 540 1100"); stay(12)
if LIVE: ingest(LIVE)
stay(12)
if LIVE: ingest(LIVE)
stay(6)
mark("settings, five pages")
for a in ("SETTINGS", "WIFI_SETTINGS", "DISPLAY_SETTINGS", "SOUND_SETTINGS", "APPLICATION_SETTINGS"):
    sh(f"am start -a android.settings.{a}"); time.sleep(5)
for _ in range(3): sh("input keyevent KEYCODE_BACK"); time.sleep(3)
mark("home"); home()
mark("chrome"); url(C, "https://example.com/"); stay(25); shot("chrome")
if LIVE: ingest(LIVE)
mark("quick switch to brave without home"); launch(B); stay(20)
mark("notification shade over brave"); sh("cmd statusbar expand-notifications"); time.sleep(6); sh("cmd statusbar collapse"); stay(8)
mark("screen off in brave"); sh("input keyevent KEYCODE_SLEEP"); time.sleep(20)
mark("screen on, brave"); sh("input keyevent KEYCODE_WAKEUP"); time.sleep(1); sh("wm dismiss-keyguard"); stay(20)
if LIVE: ingest(LIVE)
mark("brave crashes on screen"); sh(f"am crash {B}"); time.sleep(2); sh(f"am force-stop {B}"); time.sleep(6)
mark("brave again"); url(B, "https://example.org/"); stay(20)
mark("recents, then home"); sh("input keyevent KEYCODE_APP_SWITCH"); time.sleep(3); home(); time.sleep(3)
mark("brave, recents, other app"); launch(B); stay(10); sh("input keyevent KEYCODE_APP_SWITCH"); time.sleep(3)
sh("input swipe 300 1100 900 1100 300"); time.sleep(2); shot("recents2"); sh("input tap 540 1100"); time.sleep(10)
mark("other apps")
for p in ("com.google.android.contacts", "com.google.android.deskclock", "com.google.android.youtube", "com.google.android.apps.maps"):
    if sh(f"pm path {p}"): launch(p); time.sleep(8)
mark("home end"); home(); time.sleep(5)
T1 = now(); samp.terminate()
json.dump({"T0": T0, "T1": T1, "marks": marks}, open("out/marks.json", "w"))
open("out/usagestats.txt", "w").write(sh("dumpsys usagestats", t=90))

def pull(v):
    fs = [f for f in sh(f"find /data/data/{pkg(v.replace('live-', ''))} -name '*.db*' -not -path '*webview*'").split() if "sqlite" in f]
    print(v, fs)
    d = f"out/{v}"; os.makedirs(d, exist_ok=True)
    for f in fs: adb("pull", f, d)
if LIVE:
    ingest(LIVE); time.sleep(17); ingest(LIVE); time.sleep(3); sh(f"am force-stop {pkg(LIVE)}"); pull(f"live-{LIVE}"); adb("uninstall", pkg(LIVE))
for v in VERS:
    sh("logcat -c"); install(v); launch(pkg(v)); time.sleep(5); ingest(v); time.sleep(17); ingest(v); time.sleep(3); shot(v); pull(v)
    open(f"out/log-{v}.txt", "w").write("\n".join(l for l in sh("logcat -d").splitlines() if "activitywatch" in l.lower() or "Session" in l or "UsageStats" in l)[:400000])
    adb("uninstall", pkg(v))
subprocess.run(["python3", "cmp.py", "out"])
