# A person with VS Code and Firefox on Windows sets title rules for aw-watcher-window as our README says, or types the characters.
# Prints, per case, whether the watcher lives and what the server has. The programs, the server (v0.14.6) and the windows are real.
import os, sys, time, json, subprocess as S, tempfile, pathlib, locale, urllib.request as U, ctypes, shutil, re
from ctypes import wintypes as W
sys.stdout.reconfigure(encoding="utf-8")
STATE = os.environ["STATE"]; u = ctypes.windll.user32; T = pathlib.Path(tempfile.mkdtemp())
u.SetForegroundWindow.argtypes = u.ShowWindow.argtypes = None; u.GetForegroundWindow.restype = W.HWND
print("system encoding", locale.getpreferredencoding(False), "| state", STATE, flush=True)
api = "http://127.0.0.1:5600/api/0/"
get = lambda p: json.load(U.urlopen(api + p, timeout=5))
def title(h): b = ctypes.create_unicode_buffer(512); u.GetWindowTextW(W.HWND(h), b, 512); return b.value
def windows():
    out = []
    @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
    def cb(h, _):
        if u.IsWindowVisible(W.HWND(h)) and title(h): out.append((h, title(h)))
        return True
    u.EnumWindows(cb, 0); return out
def find(end, secs=40):
    for _ in range(secs * 2):
        for h, t in windows():
            if t.endswith(end): return h
        time.sleep(.5)
    raise SystemExit(f"no window ending in {end!r}: {[t for _, t in windows()]}")
def front(h):
    H = W.HWND(h)
    u.keybd_event(0x12, 0, 0, 0); u.SetForegroundWindow(H); u.keybd_event(0x12, 0, 2, 0); time.sleep(.3)
    if u.GetForegroundWindow() != h: u.ShowWindow(H, 6); u.ShowWindow(H, 9); u.SetForegroundWindow(H); time.sleep(.3)
    return u.GetForegroundWindow() == h
srv = S.Popen([r"C:\t\activitywatch\aw-server-rust\aw-server-rust.exe"], stdout=S.DEVNULL, stderr=S.DEVNULL)
page = T / "a.html"; page.write_text("<title>(3) Inbox</title><script>let n=3;setInterval(()=>document.title=`(${++n}) Inbox`,2000)</script>")
(T / "ff").mkdir()
S.Popen([os.environ["ProgramFiles"] + r"\Mozilla Firefox\firefox.exe", "-no-remote", "-profile", str(T / "ff"), page.as_uri()])
ud = T / "vs"; (ud / "User").mkdir(parents=True)
(ud / "User" / "settings.json").write_text(json.dumps({"workbench.startupEditor": "none", "security.workspace.trust.enabled": False, "telemetry.telemetryLevel": "off", "update.mode": "none", "files.autoSave": "off", "files.hotExit": "off"}))
proj = T / "project"; proj.mkdir(); (proj / "main.py").write_text("a = 1\n")
S.Popen([r"C:\code\Code.exe", "--user-data-dir", str(ud), "--extensions-dir", str(T / "ext"), "--skip-welcome", "--skip-release-notes", "--disable-workspace-trust", "--disable-gpu", str(proj), "-g", str(proj / "main.py")], stdout=S.DEVNULL, stderr=S.DEVNULL)
ff, vs = find("Mozilla Firefox"), find("Visual Studio Code"); time.sleep(8)
def key(vk, hold=None):
    if hold: u.keybd_event(hold, 0, 0, 0)
    u.keybd_event(vk, 0, 0, 0); u.keybd_event(vk, 0, 2, 0)
    if hold: u.keybd_event(hold, 0, 2, 0)
    time.sleep(1.2)
print("front:", front(vs), repr(title(vs))); key(0x1B); key(0x31, 0x11); key(0x58)
print("typed:", ascii(title(vs))); print("firefox:", ascii(title(ff)), flush=True)
cfg = pathlib.Path(os.environ["LOCALAPPDATA"]) / "activitywatch" / "activitywatch" / "aw-watcher-window" / "aw-watcher-window.toml"
exe = [r"C:\t\activitywatch\aw-watcher-window\aw-watcher-window.exe"] if STATE == "release" else [shutil.which("aw-watcher-window")]
readme = pathlib.Path("watcher/README.md").read_text(encoding="utf-8").split("```toml\n", 1)[1].split("```", 1)[0]
rule = lambda pat, app: f'\n[[aw-watcher-window.privacy_filter]]\npattern = "{pat}"\naction = "rewrite"\nreplacement = ""\napp = "{app}"\n'
excl = lambda s: lambda t: re.sub(r"(?m)^#\s?exclude_titles = \[\]\r?$", lambda m: f'exclude_titles = ["{s}"]', t)
CASES = {"nothing changed": lambda t: t}
if STATE == "release":
    CASES.update({"exclude_titles with the dot": excl("\u25cf"), "exclude_titles with a long dash": excl("\u2014 Mozilla Firefox")})
else:
    CASES.update({"README rules pasted": lambda t: t + "\n" + readme, "own rule with the dot typed, Code.exe": lambda t: t + rule("^\u25cf ", "Code.exe"), "own rule with the long dash typed, firefox.exe": lambda t: t + rule(" \u2014 Mozilla Firefox$", "firefox.exe")})
def run(log): return S.Popen(exe, stdout=log, stderr=log)
shutil.rmtree(cfg.parent, ignore_errors=True); p = run(S.DEVNULL)
for _ in range(60):
    if cfg.exists() and cfg.stat().st_size: break
    time.sleep(.5)
time.sleep(2); S.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True); base = cfg.read_text(encoding="utf-8")
for name, edit in CASES.items():
    new = edit(base); assert name == "nothing changed" or new != base, "edit changed nothing"
    cfg.write_bytes(new.encode("utf-8"))
    for b in get("buckets/"): U.urlopen(U.Request(api + "buckets/" + b + "?force=1", method="DELETE"))
    lf = pathlib.Path("out") / (re.sub(r"\W+", "-", name) + ".log"); log = open(lf, "wb"); p = run(log); time.sleep(4); ok = []
    for h in (vs, ff, vs, ff): ok.append(front(h)); time.sleep(5)
    alive = p.poll() is None; bs = [b for b in get("buckets/") if "window" in b]; ev = get(f"buckets/{bs[0]}/events") if bs else []
    print(f"\n== {name}: watcher alive {alive}, exit {p.poll()}, windows came to front {ok}, {len(ev)} events")
    for e in reversed(ev): print("  ", round(e["duration"], 1), e["data"].get("app"), "|", e["data"].get("title"))
    S.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True); log.close()
    print("\n".join("   log| " + l[:200] for l in lf.read_text(encoding="utf-8", errors="replace").splitlines() if re.search("rror|xception|skipped", l))[-900:], flush=True)
srv.kill(); sys.stdout.flush()
os._exit(0)
