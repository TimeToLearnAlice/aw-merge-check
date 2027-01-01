# Does ActivityWatch count a locked Windows as work? Locks the screen for real (what Win+L does) while something keeps
# moving the mouse, and compares aw-watcher-afk of v0.14.6 with master, each with its own server. Then unlocks.
import ctypes, json, os, pathlib, subprocess as S, sys, tempfile, threading, time, urllib.request as U
from ctypes import wintypes as W
sys.stdout.reconfigure(encoding="utf-8"); O = pathlib.Path("out"); O.mkdir(exist_ok=True)
u = ctypes.WinDLL("user32", use_last_error=True); k = ctypes.WinDLL("kernel32", use_last_error=True); wts = ctypes.WinDLL("wtsapi32")
u.GetForegroundWindow.restype = W.HWND; u.GetWindowTextW.argtypes = [W.HWND, W.LPWSTR, ctypes.c_int]
u.GetWindowThreadProcessId.argtypes = [W.HWND, ctypes.POINTER(W.DWORD)]
k.OpenProcess.restype = W.HANDLE; k.QueryFullProcessImageNameW.argtypes = [W.HANDLE, W.DWORD, W.LPWSTR, ctypes.POINTER(W.DWORD)]
k.CloseHandle.argtypes = [W.HANDLE]
from aw_watcher_afk import windows as M
from aw_watcher_afk.windows import _input_desktop_is_locked, seconds_since_last_input
u.OpenInputDesktop.restype = W.HANDLE; u.GetUserObjectInformationW.argtypes = [W.HANDLE, ctypes.c_int, W.LPVOID, W.DWORD, ctypes.POINTER(W.DWORD)]; u.CloseDesktop.argtypes = [W.HANDLE]
def desktop():
    d = u.OpenInputDesktop(0, False, 1)
    if not d: return f"error {ctypes.get_last_error()}"
    b = ctypes.create_unicode_buffer(256); n = W.DWORD(); ok = u.GetUserObjectInformationW(d, 2, b, 512, ctypes.byref(n)); e = ctypes.get_last_error(); u.CloseDesktop(d)
    return b.value if ok else f"name error {e}"
def front():
    h = u.GetForegroundWindow()
    if not h: return "nothing"
    b = ctypes.create_unicode_buffer(256); u.GetWindowTextW(h, b, 256); p = W.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p))
    q = k.OpenProcess(0x1000, False, p.value); n = W.DWORD(512); e = ctypes.create_unicode_buffer(512)
    if q: k.QueryFullProcessImageNameW(q, 0, e, ctypes.byref(n)); k.CloseHandle(q)
    return f"{os.path.basename(e.value) or p.value} | {b.value}"
def lockapp():
    out = []
    @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
    def cb(h, _):
        b = ctypes.create_unicode_buffer(256); u.GetWindowTextW(W.HWND(h), b, 256)
        if "lock screen" in b.value.lower(): out.append(f"{b.value} visible={u.IsWindowVisible(W.HWND(h))}")
        return True
    u.EnumWindows(cb, 0); return out
def procs(): return [p for p in ("explorer.exe", "LockApp.exe", "LogonUI.exe") if p.lower() in sh("tasklist").lower()]
def session():
    p = ctypes.c_void_p(); n = W.DWORD()
    if not wts.WTSQuerySessionInformationW(None, W.DWORD(0xFFFFFFFF), 25, ctypes.byref(p), ctypes.byref(n)): return "?"
    v = (ctypes.c_int * 5).from_buffer_copy(ctypes.string_at(p, 20)); wts.WTSFreeMemory(p); return f"state {v[3]} flag {v[4]} ({ {0: 'locked', 1: 'unlocked'}.get(v[4], '?')})"
def sh(c): r = S.run(c, shell=True, capture_output=True, text=True, errors="replace"); return (r.stdout + r.stderr).strip()
print(sys.getwindowsversion(), "\n" + sh("query session"), "\n" + sh('powershell -c "(Get-AppxPackage *LockApp*).PackageFullName; (Get-ComputerInfo).WindowsProductName"'), flush=True)
B = r"C:\t\activitywatch"; ps = []
def start(*a, name): ps.append(S.Popen(a, stdout=open(O / f"{name}.log", "wb"), stderr=S.STDOUT))
sid = W.DWORD(); k.ProcessIdToSessionId(k.GetCurrentProcessId(), ctypes.byref(sid))
here = os.path.abspath(".")
print("explorer etc.:", procs(), "|", sh(r'reg query "HKLM\SOFTWARE\Policies\Microsoft\Windows\Personalization"'), "|", sh(r'reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Authentication\LogonUI\SessionData"'), flush=True)
def psexec(*a): print("psexec", a[-2:], sh(subprocess_line(["PsExec64.exe", "-accepteula", "-nobanner", "-s", "-d", *a]))[-160:], flush=True)
subprocess_line = S.list2cmdline
ports = {os.environ["ONLY"]: 5601}  # one per machine: watchers of one user share the queue file of aw-client
if os.environ.get("CAD"): print("no Ctrl+Alt+Del:", sh(r'reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableCAD /t REG_DWORD /d 1 /f'))
for n, p in ports.items(): start(B + r"\aw-server-rust\aw-server-rust.exe", "--port", str(p), "--dbpath", str(pathlib.Path(tempfile.mkdtemp()) / "x.db"), "--no-legacy-import", name=f"server-{n}")
time.sleep(5)
exe = {"v0.14.6": [B + r"\aw-watcher-afk\aw-watcher-afk.exe"], "master": [sys.executable, "-m", "aw_watcher_afk"], "fix": [sys.executable, "-c", "import sys; sys.path.insert(0, 'fixlib'); import aw_watcher_afk.windows as w; assert hasattr(w, '_session_is_locked'); from aw_watcher_afk.__main__ import main; main()"]}
for n, p in ports.items():
    time.sleep(1.5)  # two at once on a fresh install: one can crash in aw-client (makedirs)
    start(*exe[n], "--host", "127.0.0.1", "--port", str(p), "--verbose", name=f"afk-{n}")
    start(B + r"\aw-watcher-window\aw-watcher-window.exe", "--host", "127.0.0.1", "--port", str(p), name=f"window-{n}")
S.Popen(["notepad.exe"]); stop = False; PHANTOM = os.environ.get("PHANTOM", "1") == "1"
def jiggle():
    i = 0
    while not stop:
        i += 1
        if PHANTOM: u.mouse_event(1, 3 if i % 2 else -3, 0, 0, 0)
        time.sleep(1)
threading.Thread(target=jiggle, daemon=True).start()
T0 = time.time(); marks = {}
def watch(secs, what):
    marks[what] = time.time(); last = None; end = time.time() + secs
    while time.time() < end:
        try: l = _input_desktop_is_locked()
        except Exception as e: l = repr(e)
        now = (desktop(), l, session(), front()); idle = seconds_since_last_input()
        if now != last or int(time.time() - T0) % 15 == 0: print(f"{time.time()-T0:5.0f}s {what:9} desktop={now[0]} master_says_locked={now[1]} session={now[2]} idle={idle:.0f} front={now[3]}", flush=True)
        last = now; time.sleep(1)
if "WWAHost.exe" in front():  # Windows 11's first-run screen, which can't be locked
    for c in (r'reg add "HKLM\SYSTEM\Setup" /v OOBEInProgress /t REG_DWORD /d 0 /f', r'reg add "HKLM\SYSTEM\Setup" /v SetupType /t REG_DWORD /d 0 /f', r'reg add "HKLM\SYSTEM\Setup" /v SystemSetupInProgress /t REG_DWORD /d 0 /f', r"takeown /f C:\Windows\System32\WWAHost.exe", r"icacls C:\Windows\System32\WWAHost.exe /grant *S-1-5-32-544:F", r"ren C:\Windows\System32\WWAHost.exe WWAHost.off", r'reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\OOBE" /v DisablePrivacyExperience /t REG_DWORD /d 1 /f', "taskkill /f /im WWAHost.exe", "taskkill /f /im CloudExperienceHostBroker.exe", "taskkill /f /im UserOOBEBroker.exe", "taskkill /f /im explorer.exe"): print(c[-60:], sh(c)[-90:])
    time.sleep(2); S.Popen(["explorer.exe"]); time.sleep(8); S.Popen(["notepad.exe"]); time.sleep(3); print("now", front(), procs())
if "explorer.exe" not in procs(): S.Popen(["explorer.exe"]); time.sleep(4); print("started explorer:", procs())
watch(12, "working"); print("LockWorkStation:", u.LockWorkStation(), ctypes.get_last_error(), flush=True)
watch(18, "locked"); print(procs(), lockapp(), flush=True)
psexec("-i", str(sid.value), "-x", sys.executable, here + r"\jig.py")
watch(25, "+ input"); print(procs(), lockapp(), flush=True)
psexec(sys.executable, here + r"\unlock.py", str(sid.value))
watch(25, "unlocked?"); print(procs(), lockapp(), flush=True); stop = True; time.sleep(1)
for n, p in ports.items():
    get = lambda q: json.load(U.urlopen(f"http://127.0.0.1:{p}/api/0/{q}", timeout=5))
    for b in get("buckets/"):
        print(f"\n== {n} {b}")
        for e in reversed(get(f"buckets/{b}/events")):
            import datetime as D
            t = D.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp() - T0
            print(f"  {t:6.1f} .. {t + e['duration']:6.1f}", e["data"])
print(pathlib.Path("C:/t/unlock.txt").read_text() if os.path.exists("C:/t/unlock.txt") else "no unlock.txt")
for p in ps: p.kill()
sys.stdout.flush(); os._exit(0)
