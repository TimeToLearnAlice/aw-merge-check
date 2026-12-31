# Titles with accents, special spaces and invisible characters against exclude_titles and privacy rules, on a real Mac:
# the released v0.14.6 as control, then aw-watcher-window and aw-server-rust at the commits below.
WW=194b9ee1b9e66c145d7dea66ac0131175f7709bc
RS=964ab2407975cb6e277335cf231993af28d84042
mkdir -p ~/w; cd ~/w
cat > w.swift <<'S'
import AppKit
for n in ["給与データ.txt","Gehälter.txt","105\u{a0}x\u{a0}148 mm.txt","Geheim\u{200b}nis.txt","Müller offen.txt","plain.txt"] {
  try! "x".write(to: URL(fileURLWithPath: CommandLine.arguments[1]).appendingPathComponent(n), atomically: true, encoding: .utf8)
}
S
swiftc w.swift -o w && ./w ~/w &
curl -sL -o aw.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-arm64.dmg &
(set -e; git clone -q https://github.com/ActivityWatch/aw-watcher-window src; cd src; git checkout -q $WW; make test-swift; make build-swift; python3 -m venv ~/v; ~/v/bin/pip -q install .
 cp aw_watcher_window/aw-watcher-window-macos "$(cd /; ~/v/bin/python -c 'import aw_watcher_window,os;print(os.path.dirname(aw_watcher_window.__file__))')/"; echo WATCHER BUILT) > build.log 2>&1 &
(set -e; git clone -q https://github.com/ActivityWatch/aw-server-rust rs; cd rs; git checkout -q $RS; cargo build -q --bin aw-server; echo SERVER BUILT) > cargo.log 2>&1 &
wait; tail -8 build.log; tail -5 cargo.log
hdiutil attach -nobrowse -quiet aw.dmg; A=$(ls -d /Volumes/*/ActivityWatch.app | head -1)
R=$(find "$A" -type f -name 'aw-server-rust' -perm +111 | head -1)
M=$(find "$A" -type f -name 'aw-watcher-window' -perm +111 | head -1); echo "$R | $M"
N=~/w/rs/target/debug/aw-server; W=~/v/bin/aw-watcher-window
C="$HOME/Library/Application Support/activitywatch/aw-watcher-window"; mkdir -p "$C"
python3 -c 'import os,unicodedata as U
for f in sorted(os.listdir(".")):
    if f.endswith(".txt"): print("FILE",ascii(f),"NFC" if U.is_normalized("NFC",f) else "NFD")'
server() { pkill -f aw-server; sleep 2; "$1" > server.log 2>&1 & sleep 6; curl -s localhost:5600/api/0/info; echo; }
rules() { echo "server rules: $(curl -s -w '%{http_code}' -X POST -H 'Content-Type: application/json' -d "$1" localhost:5600/api/0/settings/privacy_filters)"; }
conf() { cat > "$C/aw-watcher-window.toml"; }
one() { # NAME COMMAND...
  n=$1; shift
  for b in $(curl -s localhost:5600/api/0/buckets/ | python3 -c 'import json,sys; print(*json.load(sys.stdin))'); do curl -s -X DELETE "localhost:5600/api/0/buckets/$b?force=1" >/dev/null; done
  open -a TextEdit plain.txt; sleep 2
  "$@" > "w-$n.log" 2>&1 & p=$!
  sleep 6
  for f in 給*.txt Geh*lter.txt 105*.txt Geheim*.txt M*offen.txt plain.txt; do [ -e "$f" ] && open -a TextEdit "$f" && sleep 5; done
  kill $p; sleep 1; pkill -f aw-watcher-window; tail -3 "w-$n.log"
  python3 - "$n" <<'P'
import json,sys,urllib.request as u,unicodedata as U
g=lambda p: json.load(u.urlopen("http://localhost:5600/api/0/buckets/"+p)); n=sys.argv[1]; seen=[]
for b in g(""):
    for e in g(b+"/events?limit=60")[::-1]:
        t=e["data"].get("title",""); seen.append(t); print("RESULT",n,e["data"].get("app"),ascii(t),"NFC" if U.is_normalized("NFC",t) else "NFD",round(e["duration"],1))
flat=lambda t: U.normalize("NFC",t).replace("\u200b","").replace("\u00a0"," ")
leak=[w for w in("データ","Gehälter","105 x 148","Geheimnis") if any(w in flat(t) for t in seen)]
kept=[w for w in("Müller offen","plain") if any(w in flat(t) for t in seen)]
print("SUMMARY",n,"events",len(seen),"LEAKED",len(leak),"of 4",ascii(leak),"unrelated recorded",len(kept),"of 2")
P
}
server "$R"
X='[aw-watcher-window]
exclude_titles = ["データ", "gehälter", "105 x 148", "geheimnis"]'
conf <<<"$X"
one released "$M"
one master-swift $W
one master-jxa $W --strategy jxa
conf <<'T'
[aw-watcher-window]
[[aw-watcher-window.privacy_filter]]
pattern = "データ"
action = "drop"
[[aw-watcher-window.privacy_filter]]
pattern = "Gehälter|Geheimnis"
[[aw-watcher-window.privacy_filter]]
pattern = "105 x 148"
action = "rewrite"
replacement = "Size"
T
one master-jxa-filter $W --strategy jxa
conf <<<'[aw-watcher-window]'
Q='[{"enabled":true,"field":"title","pattern":"データ","action":"drop"},{"enabled":true,"field":"title","pattern":"Gehälter|Geheimnis","action":"redact","replacement":"REDACTED"},{"enabled":true,"field":"title","pattern":"105 x 148","action":"redact","replacement":"Size"}]'
rules "$Q"
one server-released "$M"
server "$N"
rules "$Q"
one server-master "$M"
mkdir -p "$GITHUB_WORKSPACE/out"; screencapture -x "$GITHUB_WORKSPACE/out/s.png"; cp *.log "$GITHUB_WORKSPACE/out/"
true
