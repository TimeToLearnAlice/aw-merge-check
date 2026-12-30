# What the released macOS watcher (v0.14.6) stores for private windows. One line per case.
import faulthandler, glob, http.server, json, os, pathlib, shutil, sqlite3, subprocess as S, tempfile, threading, time
T0 = time.time()
def say(*a): print(f"[{time.time() - T0:5.1f}]", *a, flush=True)
faulthandler.dump_traceback_later(210, exit=True)  # says where it hangs
def sh(*a, **k):
    try: r = S.run(a, capture_output=True, text=True, timeout=k.get("timeout", 10)); return (r.stdout + r.stderr).strip()
    except S.TimeoutExpired: return "TIMEOUT"
def osa(s): return sh("osascript", "-e", s)
helper = glob.glob("app/**/aw-watcher-window-macos", recursive=True)[0]
helper = os.path.abspath(helper); os.chmod(helper, 0o755)
# This machine has nobody who can click "Allow": give the same answers a user gives.
def grant(db):
    c = sqlite3.connect(db); cols = [r[1] for r in c.execute("pragma table_info(access)")]
    rows = [dict(zip(cols, r)) for r in c.execute("select * from access")]
    base = [r for r in rows if r["service"] == "kTCCServiceAccessibility"] or rows
    clients = {(r["client"], r["client_type"]) for r in rows} | {(helper, 1), ("/usr/bin/osascript", 1), ("/bin/bash", 1)}
    n = 0
    for cl, ct in clients:
        for svc, obj in [("kTCCServiceAccessibility", "UNUSED")] + [("kTCCServiceAppleEvents", o) for o in ("com.google.Chrome", "com.apple.systemevents", "com.apple.Safari")]:
            d = dict(base[0], service=svc, client=cl, client_type=ct, auth_value=2, csreq=None, indirect_object_identifier=obj, indirect_object_code_identity=None)
            if "indirect_object_identifier_type" in d: d["indirect_object_identifier_type"] = 0
            c.execute(f"insert or replace into access ({','.join(d)}) values ({','.join('?' * len(d))})", list(d.values())); n += 1
    c.commit(); print("granted", n, "in", db, flush=True)
if os.geteuid() == 0:
    grant("/Library/Application Support/com.apple.TCC/TCC.db"); raise SystemExit
grant(os.path.expanduser("~/Library/Application Support/com.apple.TCC/TCC.db"))
say(sh("sudo", "-E", "python3", "probe.py")); say("tccd", sh("sudo", "killall", "tccd")); time.sleep(2)
got = []; os.makedirs("out", exist_ok=True)
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(s):
        b = s.rfile.read(int(s.headers.get("Content-Length") or 0))
        if "heartbeat" in s.path: got.append(json.loads(b)["data"])
        s.send_response(200); s.send_header("Content-Type", "application/json"); s.end_headers(); s.wfile.write(b"{}")
    do_GET = do_POST
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 5999), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
say("server"); w = S.Popen([helper, "http://127.0.0.1:5999", "b", "h", "c"], stdout=open("out/w.log", "w"), stderr=S.STDOUT)
page = pathlib.Path(tempfile.mkdtemp()) / "a.html"
page.write_text("<title>secret one</title><script>setTimeout(()=>document.title='secret two',4000)</script>secret")
url = page.as_uri()
def go(app, label, *runs, keys=None):
    if not os.path.isdir(f"/Applications/{app}.app"): return print(app, "not installed")
    prof = tempfile.mkdtemp()
    if app == "Firefox":
        pathlib.Path(prof, "user.js").write_text('user_pref("browser.aboutwelcome.enabled",false);user_pref("datareporting.policy.dataSubmissionEnabled",false);user_pref("browser.shell.checkDefaultBrowser",false);user_pref("termsofuse.bypassNotification",true);')
        base = ["-no-remote", "-profile", prof]
    else: base = ["--no-first-run", "--no-default-browser-check", "--user-data-dir=" + prof]
    for i, r in enumerate(runs):
        if i: time.sleep(5)
        got.clear(); exe = glob.glob(f"/Applications/{app}.app/Contents/MacOS/" + ("firefox" if app == "Firefox" else app))[0]; S.Popen([exe, *base, *r], stdout=S.DEVNULL, stderr=S.DEVNULL, start_new_session=True); say("started", app, label)
    time.sleep(6); sh("screencapture", "-x", f"out/{app}-{label}.png".replace(" ", "_").replace(",", "")); say("stored so far", json.dumps(got[-3:]))
    ax = osa(f'tell application "System Events" to get name of windows of (first process whose frontmost is true)')
    mode = osa('tell application "Google Chrome" to get {name, mode, given name} of windows') if app == "Google Chrome" else ""
    time.sleep(4); seen = []
    for d in got:
        if d not in seen: seen.append(d)
    print(f"## {app} | {label}\n   stored: {json.dumps(seen)}\n   window title: {ax}\n   script: {mode}", flush=True)
    sh("pkill", "-f", f"/Applications/{app}.app"); time.sleep(3)
C, E, N = "Google Chrome", "Microsoft Edge", "--window-name=Private window"
CASES = {
    "chrome-edge": [(C, "throwaway", [url]), (C, "private", ["--incognito", url]), (C, "normal", [url]), (C, "private, normal one open", [url], ["--incognito", url]), (E, "private", ["--inprivate", url]), (E, "normal", [url])],
    "chrome": [(C, "normal", [url]), (C, "private", ["--incognito", url])],
    "chrome-more": [(C, "private, normal one open", [url], ["--incognito", url]), (C, "private named", ["--incognito", N, url])],
    "edge": [(E, "normal", [url]), (E, "private", ["--inprivate", url])],
    "firefox": [("Firefox", "normal", [url]), ("Firefox", "private", ["-private-window", url])],
}
for case in CASES[os.environ["CASES"]]: go(*case)
print("helper still runs:", w.poll() is None); w.terminate(); print(open("out/w.log").read()[-3000:], flush=True); os._exit(0)
