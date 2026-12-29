# The released app on Windows starts aw-watcher-spotify (installed with pipx) as a module; Spotify is a stand-in on this machine.
import os, sys, time, json, re, shutil, pathlib, subprocess as S, urllib.request as U
sys.stdout.reconfigure(encoding="utf-8")
APP = os.environ["APP"]; TITLES = "Hello|夜に駆ける"
env = lambda k: S.run([sys.executable, "-m", "pipx", "environment", "--value", k], capture_output=True, text=True).stdout.strip()
venv, bin_ = pathlib.Path(env("PIPX_LOCAL_VENVS")) / "aw-watcher-spotify", env("PIPX_BIN_DIR")
site = venv / "Lib" / "site-packages"; shutil.copy("spot_fake.py", site); (site / "spot_fake.pth").write_text("import spot_fake\n")
os.environ["PATH"] = bin_ + os.pathsep + os.environ["PATH"]
print(APP, "| bin", bin_, "|", S.run([venv / "Scripts" / "python.exe", "-c", "import sys,locale;print(sys.version.split()[0], locale.getpreferredencoding(False))"], capture_output=True, text=True).stdout.strip())
first = S.run(["aw-watcher-spotify"], capture_output=True, text=True); print("first run, exit", first.returncode, first.stderr.strip()[-330:])
base = pathlib.Path(os.environ["LOCALAPPDATA"]) / "activitywatch"
cfg = next(base.rglob("aw-watcher-spotify.toml")); t = cfg.read_text()
for k, v in dict(username="alice", client_id="id", client_secret="secret").items(): t = t.replace(f'#{k} = ""', f'{k} = "{v}"')
cfg.write_text(t.replace("#poll_time = 5.0", "poll_time = 1.0")); print("config", cfg)
S.Popen([sys.executable, "fake.py", "ok", "out/spotify.jsonl", TITLES], env={**os.environ, "PYTHONUTF8": "1"})
main = r"C:\t\activitywatch\aw-tauri.exe" if APP == "tauri" else r"C:\t\activitywatch\aw-qt.exe"
def start(): return S.Popen([main], stdin=S.DEVNULL, stdout=S.DEVNULL, stderr=S.DEVNULL, creationflags=S.DETACHED_PROCESS)
def stop(): S.run("taskkill /F /T /IM aw-tauri.exe & taskkill /F /T /IM aw-qt.exe & taskkill /F /IM aw-watcher-spotify.exe & taskkill /F /IM aw-server.exe & taskkill /F /IM aw-watcher-window.exe & taskkill /F /IM aw-watcher-afk.exe", shell=True, capture_output=True)
start(); time.sleep(15); stop(); time.sleep(2)
local = pathlib.Path(os.environ["LOCALAPPDATA"])
print("settings files after the first start of the app:"); [print("   ", f.relative_to(local)) for r in local.glob("activitywatch*") for f in sorted(r.rglob("*.toml"))]
# The Tauri app looks in activitywatch-default: put the watcher's settings there too, to get as far as the songs
if APP == "tauri" and os.environ["BOTH"] == "1":
    d = local / "activitywatch-default" / "activitywatch-default" / "aw-watcher-spotify"; d.mkdir(parents=True, exist_ok=True); shutil.copy(cfg, d); print("settings copied to", d)
name = "config.toml" if APP == "tauri" else "aw-qt.toml"
for f in base.rglob(name):
    if APP in str(f) or "aw-qt" in str(f):
        t = f.read_text(encoding="utf-8"); n = re.sub(r"(?m)^#?\s*((?:autostart_)?modules = \[)", r'\1"aw-watcher-spotify", ', t, count=1); f.write_text(n, encoding="utf-8")
        print("app config", f, "|", re.findall(r"(?m)^.*modules = \[.*", n))
start(); time.sleep(45)
b = json.load(U.urlopen("http://127.0.0.1:5600/api/0/buckets/", timeout=5)); print("buckets", list(b))
for k in b:
    if "spotify" in k:
        for e in reversed(json.load(U.urlopen(f"http://127.0.0.1:5600/api/0/buckets/{k}/events?limit=50", timeout=5))): print("  RECORDED %5.1f s  %s" % (e["duration"], e["data"]["title"]))
print("songs asked for:", sum('"song"' in l for l in open("out/spotify.jsonl")), "| watcher runs:", "aw-watcher-spotify.exe" in S.run("tasklist", capture_output=True, text=True).stdout)
stop()
for f in (f for r in local.glob("activitywatch*") for f in r.rglob("*.log")):
    if "spotify" in str(f).lower() or "tauri" in str(f).lower() or "aw-qt" in str(f).lower(): shutil.copy(f, "out")
