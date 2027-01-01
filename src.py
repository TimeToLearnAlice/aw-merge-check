"""aw-qt as the guide says; is everything running and recording?"""
import json, subprocess, sys, time, urllib.request, shutil
f = open(sys.argv[1] + "/qt.log", "w"); p = subprocess.Popen([shutil.which("aw-qt"), "--testing", "-v"], stdout=f, stderr=f)
n = subprocess.Popen(["notepad.exe"])
def get(u): return json.load(urllib.request.urlopen("http://127.0.0.1:5666/api/0/" + u, timeout=5))
for _ in range(40):
    time.sleep(1)
    try:
        b = get("buckets/")
        ev = {k: get(f"buckets/{k}/events?limit=3") for k in b}
        if len(ev) >= 2 and all(ev.values()): break
    except Exception as e: ev = repr(e)
for k, v in (ev.items() if isinstance(ev, dict) else [("none", ev)]): print("@@ recorded", k, [e["data"] for e in v] if isinstance(v, list) else v)
subprocess.run("taskkill /F /IM notepad.exe & taskkill /F /IM aw-qt.exe & taskkill /F /IM python.exe /FI \"PID ne %d\"" % __import__("os").getpid(), shell=True, capture_output=True)
