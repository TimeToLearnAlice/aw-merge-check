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
from pywinauto import Desktop
import re
def mt():
    r = []
    for w in Desktop(backend="uia").windows():
        try:
            if "anic" in (w.window_text() or "") or "anic" in S.run(["tasklist","/fi",f"PID eq {w.process_id()}","/fo","csv","/nh"],capture_output=True,text=True).stdout: r.append(w)
        except Exception: pass
    return r
def dump(tag):
    for w in mt():
        try: say(tag, "WINDOW", w.window_text(), [(c.element_info.control_type, c.window_text()[:50]) for c in w.descendants() if c.window_text() and c.window_text() != "System.Windows.Documents.Hyperlink"][-70:])
        except Exception as e: say(tag, e)
def click(pat):
    for w in mt():
        try:
            for c in w.descendants():
                if re.search(pat, c.window_text() or "", re.I) and c.is_visible():
                    say("click", c.element_info.control_type, c.window_text()); c.click_input(); return True
        except Exception as e: say("click", e)
S.Popen([main]); time.sleep(12); shot("01-start")
def press(pat):
    for w in mt():
        for c in w.descendants(control_type="Button"):
            try:
                if re.search(pat, c.window_text() or "", re.I): say("press", c.window_text()); c.invoke(); return True
            except Exception as e: say("press", e)
any(click("this machine only") or time.sleep(3) for _ in range(20)); time.sleep(2); click({"free": r"^standard \(free\)", "trial": r"^professional \(trial\)"}[os.environ["ED"]]); time.sleep(1); dump("license")
for i in range(6):
    if not (press(r"^yes") or press(r"^(finish|start|ok|continue|save|done|apply|get started)") or press(r"^next")): break
    time.sleep(3); shot(f"01-{i}"); dump(f"step {i}")
t0 = time.time()
(pathlib.Path("note-a.txt")).write_text("a"); (pathlib.Path("note-b.txt")).write_text("b")
u = ctypes.windll.user32
u.FindWindowW.restype = ctypes.c_void_p
for i in range(1):
    for cmd in (["notepad.exe", "note-a.txt"], ["mspaint.exe"], ["notepad.exe", "note-b.txt"]):
        p = S.Popen(cmd)
        for _ in range(11):
            time.sleep(1); u.mouse_event(1, 3, 3, 0, 0)
        if i == 0: shot("02-" + cmd[-1])
        p.terminate()
shot("03-end"); time.sleep(5); S.Popen([main]); time.sleep(6); shot("04-main"); dump("main")
from pywinauto import mouse, keyboard
w = [w for w in mt() if w.rectangle().width() > 600][0]; r = w.rectangle(); X, Y = r.left, r.top; say("window", X, Y)
at = lambda x, y: mouse.click(coords=(X + x - 41, Y + y - 17))
at(667, 89); time.sleep(3); keyboard.send_keys("Client A, Design", with_spaces=True); time.sleep(1); shot("05-typed"); mouse.click(coords=(200, 350)); keyboard.send_keys("first draft", with_spaces=True); mouse.click(coords=(868, 651)); time.sleep(12); shot("06-running")
at(667, 89); time.sleep(3); shot("07-stopped"); dump("stopped"); time.sleep(3)
for who in ("published", "fixed"):
    for f in (r"C:\mt\Data\ManicTimeCore.db", r"C:\mt\Data\ManicTimeReports.db"):
        r = S.run([rf"{who}\Scripts\aw-import-manictime.exe", "preview", f], capture_output=True, text=True, encoding="utf-8", errors="replace", env={**os.environ, "COLUMNS": "150"})
        for l in (r.stdout + r.stderr).splitlines()[-24:]: say(who, os.path.basename(f), r.returncode, l)
dbs = [d for r in (r"C:\mt", os.environ["LOCALAPPDATA"], os.environ["APPDATA"], r"C:\ProgramData") for d in glob.glob(r + r"\**\*anic*.db*", recursive=True)]
for d in dbs:
    if d.endswith('.db'): s = sqlite3.connect(d); t = sqlite3.connect(out / os.path.basename(d)); s.backup(t); t.close(); s.close()
for d in glob.glob("out/*.db"):
    say("==", d); c = sqlite3.connect(d)
    for n, s in c.execute("select name, sql from sqlite_master where type='table'").fetchall():
        k = c.execute(f'select count(*) from "{n}"').fetchone()[0]
        if k: say(n, k)
for m in mtc:
    h = S.run([m, "help", "export"], capture_output=True, text=True, timeout=60); say("help", h.returncode, h.stdout[:2500], h.stderr[:800])
    for t in ("ManicTime/Applications", "ManicTime/Tags", "ManicTime/ComputerUsage"):
        r = S.run([m, "export", t, str(out / (t.split("/")[1] + ".csv")), "/fd:" + time.strftime("%Y-%m-%d")], capture_output=True, text=True, timeout=90)
        say(t, r.returncode, r.stdout[-300:], r.stderr[-300:])
say("local now", time.strftime("%H:%M:%S %z"), "utc", time.strftime("%H:%M:%S", time.gmtime()))
