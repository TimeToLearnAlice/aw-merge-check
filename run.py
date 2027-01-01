"""Start aw-qt as the guide says, look at what runs; then start and stop each module the way the tray does."""
import json, subprocess, sys, time, urllib.request, pathlib, shutil
out = pathlib.Path(sys.argv[1])
def procs():
    r = subprocess.run(["powershell", "-NoProfile", "-c", "Get-CimInstance Win32_Process | ? { $_.Name -ne 'powershell.exe' -and $_.CommandLine -match 'aw[-_](qt|server|watcher)' -and $_.CommandLine -notmatch 'run.py|bash' } | % { \"$($_.ProcessId) < $($_.ParentProcessId) $($_.Name) $($_.CommandLine)\" }"], capture_output=True, text=True)
    return [l[:230] for l in r.stdout.splitlines() if l.strip()]
def get(u):
    try: return json.load(urllib.request.urlopen("http://127.0.0.1:5666/api/0/" + u, timeout=5))
    except Exception as e: return repr(e)[:120]
def show(t):
    print("@@ ==", t)
    for l in procs(): print("@@   ", l)
qt = shutil.which("aw-qt"); print("@@ aw-qt:", qt)
if not qt: sys.exit("@@ no aw-qt")
show("before")
with open(out / "qt.log", "w") as f:
    p = subprocess.Popen([qt, "--testing", "-v"], stdout=f, stderr=f)
    time.sleep(40)
show("aw-qt --testing, after 40 s")
print("@@ info:", get("info")); b = get("buckets/"); print("@@ buckets:", list(b) if isinstance(b, dict) else b)
try: print("@@ dashboard:", len(urllib.request.urlopen("http://127.0.0.1:5666/", timeout=5).read()), "bytes")
except Exception as e: print("@@ dashboard:", e)
print("".join("@@ qt: " + l for l in (out / "qt.log").read_text(errors="replace").splitlines(True)[:45]))
import os
me = {os.getpid(), os.getppid()}  # in a venv, python.exe is a small program that starts the real one
for l in procs():
    if int(l.split()[0]) not in me: subprocess.run(["taskkill", "/F", "/PID", l.split()[0]], capture_output=True)
time.sleep(3); show("everything ended")
# the tray's own start and stop
code = '''
import time, logging; logging.basicConfig(level=logging.INFO)
from aw_qt.manager import Manager
m = Manager(testing=True)
for n in ("aw-server", "aw-watcher-afk"):
    for x in m.modules:
        if x.name == n: print("@@ module", n, x.path, flush=True)
    m.start(n); time.sleep(12)
import sys; sys.stdout.flush(); input()
m.stop_all(); time.sleep(3); print("@@ alive after stop:", [(x.name, x.is_alive()) for x in m.modules if x.started], flush=True); input()
'''
q = subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE, text=True)
time.sleep(32); show("modules started by the manager"); print("@@ info:", get("info"))
q.stdin.write("\n"); q.stdin.flush(); time.sleep(16); show("after the tray's Quit (stop_all)"); print("@@ info:", get("info"))
q.stdin.write("\n"); q.stdin.close(); q.wait(10)
