# aw-watcher-window runs as an ordinary user, the program in front as administrator. What is recorded, and what does it cost?
import os, sys, time, json, subprocess as S, pathlib, urllib.request as U, ctypes, psutil
from ctypes import wintypes as W
import win32security as sec, win32process as wp, win32con, win32api, win32event
sys.stdout.reconfigure(encoding="utf-8")
STATE = os.environ["STATE"]; u = ctypes.windll.user32; u.GetForegroundWindow.restype = W.HWND; here = pathlib.Path.cwd()
api = "http://127.0.0.1:5600/api/0/"; get = lambda p: json.load(U.urlopen(api + p, timeout=5))

def medium(cmd, log=None):
    """Start cmd like an ordinary user's program: Administrators off, medium integrity."""
    t = sec.OpenProcessToken(win32api.GetCurrentProcess(), win32con.MAXIMUM_ALLOWED)
    r = sec.CreateRestrictedToken(t, 4, [(sec.CreateWellKnownSid(sec.WinBuiltinAdministratorsSid, None), 0)], [], [])
    sec.SetTokenInformation(r, sec.TokenIntegrityLevel, (sec.ConvertStringSidToSid("S-1-16-8192"), 0x20))
    me = sec.GetTokenInformation(t, sec.TokenUser)[0]; acl = sec.ACL()
    for who in (me, sec.ConvertStringSidToSid("S-1-5-18"), sec.CreateWellKnownSid(sec.WinBuiltinAdministratorsSid, None)): acl.AddAccessAllowedAce(sec.ACL_REVISION, 0x10000000, who)
    sec.SetTokenInformation(r, sec.TokenOwner, me); sec.SetTokenInformation(r, sec.TokenDefaultDacl, acl)
    si = wp.STARTUPINFO()
    if log:
        sa = sec.SECURITY_ATTRIBUTES(); sa.bInheritHandle = True
        import win32file
        f = win32file.CreateFile(str(log), win32con.GENERIC_WRITE, 3, sa, 2, 0x80, None)
        si.dwFlags = win32con.STARTF_USESTDHANDLES; si.hStdOutput = si.hStdError = f; si.hStdInput = win32api.GetStdHandle(-10)
    h, _, pid, _ = wp.CreateProcessAsUser(r, None, cmd, None, None, bool(log), win32con.CREATE_NEW_CONSOLE if False else 0x08000000, None, None, si)
    if log and win32event.WaitForSingleObject(h, 1500) == 0: print("  ended at once, exit code", hex(wp.GetExitCodeProcess(h) & 0xffffffff), cmd[:90], flush=True)
    return pid
def integrity(pid):
    t = sec.OpenProcessToken(win32api.OpenProcess(0x1000, False, pid), win32con.TOKEN_QUERY)
    return sec.ConvertSidToStringSid(sec.GetTokenInformation(t, sec.TokenIntegrityLevel)[0]).split("-")[-1]
def window(pid):
    for _ in range(40):
        out = []
        @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
        def cb(h, _):
            p = W.DWORD(); u.GetWindowThreadProcessId(W.HWND(h), ctypes.byref(p))
            if p.value == pid and u.IsWindowVisible(W.HWND(h)): out.append(h)
            return True
        u.EnumWindows(cb, 0)
        if out: return out[0]
        time.sleep(.5)
    raise SystemExit(f"no window of {pid}")
def front(h):
    H = W.HWND(h); u.keybd_event(0x12, 0, 0, 0); u.SetForegroundWindow(H); u.keybd_event(0x12, 0, 2, 0); time.sleep(.3)
    if u.GetForegroundWindow() != h: u.ShowWindow(H, 6); u.ShowWindow(H, 9); u.SetForegroundWindow(H); time.sleep(.3)
    return u.GetForegroundWindow() == h
def cpu():
    tree = {w} | {c.pid for c in psutil.Process(w).children(recursive=True)}
    n = {"wmi": 0, "watcher": 0}
    for p in psutil.process_iter(["name"]):
        try:
            k = "wmi" if (p.info["name"] or "").lower() == "wmiprvse.exe" else "watcher" if p.pid in tree else None
            if not k and p.info["name"] == "svchost.exe" and p.pid == winmgmt: k = "wmi"
            if k: t = p.cpu_times(); n[k] += t.user + t.system
        except psutil.Error: pass
    return n
def winmgmt_pid():
    try: return psutil.win_service_get("winmgmt").pid()
    except Exception: return None
winmgmt = winmgmt_pid()
def kill(name): S.run(["taskkill", "/F", "/T", "/IM", name], capture_output=True)
def events(kind, start=None):
    b = [b for b in get("buckets/") if kind in b]
    return list(reversed(get(f"buckets/{b[0]}/events?limit=300"))) if b else []
def wipe():
    for b in get("buckets/"): U.urlopen(U.Request(api + "buckets/" + b + "?force=1", method="DELETE"))
def show(kind="window"):
    for e in events(kind): print("  ", round(e["duration"], 1), e["data"])
def logtail(f):
    L = [l for l in open(f, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    err = [l for l in L if "rror" in l]; print(f"   log: {len(L)} lines, {len(err)} with 'error';", *dict.fromkeys(l[:170] for l in err[-6:]), sep="\n     ", flush=True)

srv = S.Popen([r"C:\aw\v0.14.6\activitywatch\aw-server-rust\aw-server-rust.exe"], stdout=S.DEVNULL, stderr=S.DEVNULL)
OTHER = os.environ["PART"] == "other"
if OTHER:  # "Run as different user": the program belongs to another administrator
    S.run('net user boss Xq7!probe /add & net localgroup Administrators boss /add', shell=True, stdin=S.DEVNULL, stdout=S.DEVNULL, stderr=S.DEVNULL, timeout=20)
    S.Popen(["powershell", "-NoProfile", "-Command", "$c = New-Object PSCredential('boss', (New-Object Net.NetworkCredential('', 'Xq7!probe')).SecurePassword); (Start-Process charmap.exe -Credential $c -WorkingDirectory C:\\Windows -PassThru).Id"], env={k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}, stdin=S.DEVNULL, stdout=open("out/ps.txt", "wb"), stderr=S.STDOUT)
    time.sleep(12); print("powershell:", open("out/ps.txt").read(), flush=True); adm = [p for p in psutil.process_iter(["name"]) if p.info["name"] == "charmap.exe"][0]
else: adm = S.Popen(["charmap.exe"])
usr = medium("notepad.exe"); time.sleep(3)
A, N = window(adm.pid), window(usr)
print(STATE, "| integrity: charmap", integrity(adm.pid), "notepad", integrity(usr), flush=True)
medium(f'"{sys.executable}" "{here}\\who.py" {adm.pid}', here / "out/who.txt"); time.sleep(8)
print("asking about the elevated charmap as an ordinary user:\n" + open("out/who.txt").read(), flush=True)
import shutil
PART = os.environ["PART"]; exe = shutil.which("aw-watcher-window") if STATE == "fix" else rf"C:\aw\{STATE}\activitywatch\aw-watcher-window\aw-watcher-window.exe"
afk = rf"C:\aw\v0.14.6\activitywatch\aw-watcher-afk\aw-watcher-afk.exe"

def start(log):
    global w
    wipe(); w = medium(exe, here / f"out/{log}.log"); time.sleep(8); print("watcher alive", psutil.pid_exists(w), "integrity", integrity(w) if psutil.pid_exists(w) else None, flush=True)
def nowmi():
    S.run("sc config winmgmt start= disabled & net stop winmgmt /y", shell=True, capture_output=True); print("WMI service:", psutil.win_service_get("winmgmt").status(), flush=True)
def walk():
    ok = [front(N)]; time.sleep(5); ok.append(front(A)); time.sleep(12); ok.append(front(N)); time.sleep(5); print("came to front", ok, "| watcher alive", psutil.pid_exists(w)); show()
if PART == "events":
    start("w"); medium(f"{afk} --timeout 6 --poll-time 1", here / "out/afk.log"); front(N); time.sleep(5); front(A)
    for _ in range(20): u.keybd_event(0x27, 0, 0, 0); u.keybd_event(0x27, 0, 2, 0); time.sleep(1)
    walk(); print(" afk:"); show("afk"); logtail("out/w.log")
elif PART == "other": start("w"); walk(); logtail("out/w.log")
elif PART == "cpu":
    start("w")
    for name, h in ("notepad", N), ("charmap as administrator", A), ("notepad", N):
        front(h); time.sleep(3); a = cpu(); time.sleep(30); b = cpu(); print(f"CPU in 30 s with {name} in front:", {k: round(b[k] - a[k], 2) for k in a}, flush=True)
elif PART == "stop":
    start("w"); nowmi(); walk(); logtail("out/w.log")
elif PART == "nowmi":
    nowmi(); start("w"); walk(); logtail("out/w.log")
srv.kill(); os._exit(0)
