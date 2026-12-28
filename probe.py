# What a private window's title says, per browser. Prints one line per case.
import os, sys, time, subprocess as S, tempfile, pathlib
win = sys.platform == "win32"
page = pathlib.Path(tempfile.mkdtemp()) / "a.html"
page.write_text("<title>secret one</title><script>setTimeout(()=>document.title='secret two',4000)</script>")
url = page.as_uri()
if win:
    import ctypes
    from ctypes import wintypes as W
    u = ctypes.windll.user32
    def titles():
        out = []
        @ctypes.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
        def cb(h, _):
            if u.IsWindowVisible(h):
                b = ctypes.create_unicode_buffer(512); u.GetWindowTextW(h, b, 512)
                if b.value: out.append(b.value)
            return True
        u.EnumWindows(cb, 0); return out
    P = [os.environ["ProgramFiles"], os.environ["ProgramFiles(x86)"]]
    find = lambda *t: next((str(pathlib.Path(p, *t)) for p in P if pathlib.Path(p, *t).exists()), None)
    B = {"chrome": find("Google", "Chrome", "Application", "chrome.exe"), "edge": find("Microsoft", "Edge", "Application", "msedge.exe"), "firefox": find("Mozilla Firefox", "firefox.exe")}
else:
    def titles():
        r = S.run(["osascript", "-e", 'tell application "Google Chrome" to get {name, mode, given name} of windows'], capture_output=True, text=True, timeout=30)
        return [(r.stdout + r.stderr).strip()]
    B = {"chrome": "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
def go(name, exe, label, first, then=None):
    prof = tempfile.mkdtemp()
    base = [exe, "-no-remote", "-profile", prof] if name == "firefox" else [exe, "--no-first-run", "--no-default-browser-check", "--user-data-dir=" + prof]
    ps = [S.Popen(base + first, stdout=S.DEVNULL, stderr=S.DEVNULL)]
    time.sleep(6 if then else 3)
    if then: ps.append(S.Popen(base + then, stdout=S.DEVNULL, stderr=S.DEVNULL))
    seen = []
    for _ in range(12):
        time.sleep(1)
        for t in titles():
            if t not in seen: seen.append(t)
    print(name, "|", label, "|", [t for t in seen if t not in idle], flush=True)
    if win: S.run(["taskkill", "/F", "/T", "/IM", os.path.basename(exe)], capture_output=True)
    else: S.run(["pkill", "-f", "Google Chrome"])
    time.sleep(2)
idle = titles() if win else []
for n, e in B.items():
    if not e: print(n, "not installed"); continue
    if n == "firefox":
        go(n, e, "normal", [url]); go(n, e, "private", ["-private-window", url]); continue
    priv = "--inprivate" if n == "edge" else "--incognito"
    go(n, e, "normal", [url])
    go(n, e, "private", [priv, url])
    go(n, e, "private named", [priv, "--window-name=Private window", url])
    go(n, e, "private named, browser already open", ["about:blank"], [priv, "--window-name=Private window", url])
