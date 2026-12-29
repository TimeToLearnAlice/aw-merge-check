set -x
mkdir -p ~/w; cd ~/w
cat > w.swift <<'S'
import AppKit
for n in ["給与データ.txt","Gehälter.txt","plain.txt"] {
  try! "x".write(to: URL(fileURLWithPath: CommandLine.arguments[1]).appendingPathComponent(n), atomically: true, encoding: .utf8)
}
S
swiftc w.swift -o w && ./w ~/w &
curl -sL -o aw.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-arm64.dmg &
(git clone -q -b fix/unicode-forms https://github.com/TimeToLearnAlice/aw-watcher-window src && cd src && make test-swift && make build-swift && python3 -m venv ~/v && ~/v/bin/pip -q install . && cp aw_watcher_window/aw-watcher-window-macos $(~/v/bin/python -c 'import aw_watcher_window,os;print(os.path.dirname(aw_watcher_window.__file__))')/) > build.log 2>&1 &
wait; tail -15 build.log
hdiutil attach -nobrowse -quiet aw.dmg; A=$(ls -d /Volumes/*/ActivityWatch.app | head -1)
R=$(find "$A" -type f -name 'aw-server-rust' -perm +111 | head -1)
M=$(find "$A" -type f -name 'aw-watcher-window' -perm +111 | head -1); echo "$R | $M"
"$R" > server.log 2>&1 &
sleep 5
C="$HOME/Library/Application Support/activitywatch/aw-watcher-window"; mkdir -p "$C"
one() { # NAME COMMAND...
  n=$1; shift
  curl -s -X DELETE "localhost:5600/api/0/buckets/$(curl -s localhost:5600/api/0/buckets/ | python3 -c 'import json,sys; print(next(iter(json.load(sys.stdin)),"none"))')?force=1" >/dev/null
  open -a TextEdit plain.txt; sleep 2
  "$@" > "w-$n.log" 2>&1 & p=$!
  sleep 6
  for f in *データ.txt Geh*.txt *テ*ータ.txt plain.txt; do [ -e "$f" ] && open -a TextEdit "$f" && sleep 5; done
  kill $p; sleep 1; pkill -f aw-watcher-window; tail -4 "w-$n.log"
  curl -s localhost:5600/api/0/buckets/ | python3 -c '
import json,sys,urllib.request as u,unicodedata as U
for b in json.load(sys.stdin):
    for e in json.load(u.urlopen(f"http://localhost:5600/api/0/buckets/{b}/events?limit=30"))[::-1]:
        t=e["data"]["title"]; print("RESULT",sys.argv[1],e["data"]["app"],ascii(t),"NFC" if U.is_normalized("NFC",t) else "NFD",round(e["duration"],1))' "$n"
}
python3 -c 'import os,unicodedata as U
for f in os.listdir("."):
    if f.endswith(".txt"): print("FILE",ascii(f),"NFC" if U.is_normalized("NFC",f) else "NFD")'
printf '[aw-watcher-window]\nexclude_titles = ["データ", "gehälter"]\n' > "$C/aw-watcher-window.toml"
one released "$M"
one fixed-swift ~/v/bin/aw-watcher-window
one released-jxa "$M" --strategy jxa
one fixed-jxa ~/v/bin/aw-watcher-window --strategy jxa
screencapture -x s.png
true
