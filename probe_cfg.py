# Somebody has set exclude_title and an AFK limit in the files our docs name, then starts the Tauri app. Does it obey?
import os, sys, time, json, pathlib, subprocess as S, urllib.request as U
sys.stdout.reconfigure(encoding="utf-8")
local = pathlib.Path(os.environ["LOCALAPPDATA"]); doc = local / "activitywatch" / "activitywatch"
FILES = {"aw-watcher-window": "[aw-watcher-window]\n#exclude_title = false\n#poll_time = 1.0\n", "aw-watcher-afk": "[aw-watcher-afk]\n#timeout = 10\n#poll_time = 5\n"} if os.environ["CASE"] == "plain" else {"aw-watcher-window": "[aw-watcher-window]\nexclude_title = true\n", "aw-watcher-afk": "[aw-watcher-afk]\ntimeout = 10\npoll_time = 1\n"}
for m, t in FILES.items():
    (doc / m).mkdir(parents=True); (doc / m / f"{m}.toml").write_text(t); print("set in", doc / m / f"{m}.toml", "|", t.split("\n")[1])
note = local / "secret plan.txt"; note.write_text("x"); S.Popen(["notepad.exe", str(note)]); time.sleep(4)
S.Popen([r"C:\t\activitywatch\aw-tauri.exe"], stdin=S.DEVNULL, stdout=S.DEVNULL, stderr=S.DEVNULL, creationflags=S.DETACHED_PROCESS); time.sleep(20)
S.Popen(["notepad.exe", str(note)]); time.sleep(20)
api = "http://127.0.0.1:5600/api/0/buckets/"
for k in json.load(U.urlopen(api, timeout=5)):
    print(k.split("_")[0]); [print("   %5.1f s" % e["duration"], e["data"]) for e in reversed(json.load(U.urlopen(f"{api}{k}/events?limit=20", timeout=5)))]
print("folders:", sorted(p.name for p in local.glob("activitywatch*")))
for p in sorted(local.glob("activitywatch*/**/*.toml")): print("----", p.relative_to(local)); print(p.read_bytes()[:420])
