# ManicTime records two programs for a few minutes; then its database and its own export are kept.
import os, glob, time, subprocess as S, sqlite3, shutil, pathlib, ctypes
from PIL import ImageGrab
out = pathlib.Path("out"); out.mkdir(exist_ok=True)
say = lambda *a: print("@@", *a, flush=True)
allexe = glob.glob(r"C:\mt\**\*.exe", recursive=True); say("exes", allexe)
mtc = [e for e in allexe if os.path.basename(e).lower() == "mtc.exe"]
main = next(e for e in allexe if os.path.basename(e).lower() in ("manictimeclient.exe", "manictime.exe"))
def shot(n): 
    try: ImageGrab.grab().save(out / f"{n}.png")
    except Exception as e: say("shot", e)
S.Popen([main]); time.sleep(25); shot("01-start")
(pathlib.Path("note-a.txt")).write_text("a"); (pathlib.Path("note-b.txt")).write_text("b")
u = ctypes.windll.user32
u.FindWindowW.restype = ctypes.c_void_p
for i in range(3):
    for cmd in (["notepad.exe", "note-a.txt"], ["mspaint.exe"], ["notepad.exe", "note-b.txt"]):
        p = S.Popen(cmd)
        for _ in range(11):
            time.sleep(1); u.mouse_event(1, 3, 3, 0, 0)
        if i == 0: shot("02-" + cmd[-1])
        p.terminate()
shot("03-end"); time.sleep(20)
dbs = [d for r in (r"C:\mt", os.environ["LOCALAPPDATA"], os.environ["APPDATA"], r"C:\ProgramData") for d in glob.glob(r + r"\**\*anic*.db*", recursive=True)]
for d in dbs: say("file", d, os.path.getsize(d)); shutil.copy(d, out)
for d in glob.glob("out/*.db"):
    say("==", d); c = sqlite3.connect(d)
    for n, s in c.execute("select name, sql from sqlite_master where type='table'").fetchall():
        k = c.execute(f'select count(*) from "{n}"').fetchone()[0]
        if k: say(n, k)
for m in mtc:
    say("help", S.run([m, "help", "export"], capture_output=True, text=True, timeout=60).stdout[:3000])
    for t in ("ManicTime/Applications", "ManicTime/Tags", "ManicTime/ComputerUsage"):
        r = S.run([m, "export", t, str(out / (t.split("/")[1] + ".csv")), "/fd:" + time.strftime("%Y-%m-%d")], capture_output=True, text=True, timeout=90)
        say(t, r.returncode, r.stdout[-300:], r.stderr[-300:])
say("local now", time.strftime("%H:%M:%S %z"), "utc", time.strftime("%H:%M:%S", time.gmtime()))
