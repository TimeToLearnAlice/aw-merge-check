"""Which characters the real browsers have in their window titles, and WhatsApp's name is not tried."""
import ctypes, os, subprocess, sys, tempfile, time
if sys.platform != "win32":
    print("only Windows"); sys.exit()
d = tempfile.mkdtemp()
page = os.path.join(d, "a.html")
open(page, "w", encoding="utf-8").write("<meta charset=utf-8><title>Tarjeta (105&nbsp;x&nbsp;148 mm)</title>hi")
u = ctypes.windll.user32
def titles():
    out = []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def each(h, _):
        if u.IsWindowVisible(ctypes.c_void_p(h)):
            b = ctypes.create_unicode_buffer(500); u.GetWindowTextW(ctypes.c_void_p(h), b, 500)
            if "Tarjeta" in b.value: out.append(b.value)
        return True
    u.EnumWindows(each, None)
    return out
for name, exe in {"Edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "Chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe"}.items():
    if not os.path.exists(exe): print(name, "is not here"); continue
    subprocess.Popen([exe, "--no-first-run", "--no-default-browser-check", "--user-data-dir=" + os.path.join(d, name), page])
    for _ in range(30):
        time.sleep(1)
        if any(name in t for t in titles()): break
    print(name, [ascii(t) for t in titles()], flush=True)
