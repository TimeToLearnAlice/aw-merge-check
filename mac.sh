set -x
mkdir -p ~/w; cd ~/w
cat > w.swift <<'S'
import AppKit
let d = CommandLine.arguments[1]
for n in ["cocoa-データ.txt","cocoa-résumé.txt","cocoa-보고서.txt"] {
  try! "x".write(to: URL(fileURLWithPath: d).appendingPathComponent(n), atomically: true, encoding: .utf8)
}
S
swiftc w.swift -o w && ./w ~/w
touch 'posix-データ.txt'
python3 - <<'P'
import os,unicodedata as u
for f in sorted(os.listdir('.')):
    print('FILE',f.split('-')[0], 'NFC' if u.is_normalized('NFC',f) else 'NFD', ascii(f))
P
title() { osascript -e 'tell application "System Events" to get {name, title of front window} of (first process whose frontmost is true)' | python3 -c "import sys,unicodedata as u; t=sys.stdin.read().strip(); print('TITLE','NFC' if u.is_normalized('NFC',t) else 'NFD',ascii(t))"; }
# a rename and a save, as a person does them
osascript -e 'tell application "Finder" to make new file at (POSIX file "'$HOME/w'" as alias) with properties {name:"finder-データ.txt"}'
osascript -e 'tell application "TextEdit"
activate
make new document with properties {text:"x"}
save document 1 in POSIX file "'$HOME/w/textedit-データ.txt'"
end tell'
sleep 2; title
osascript -e 'tell application "TextEdit" to quit saving no'
for f in cocoa-データ.txt posix-データ.txt finder-データ.txt; do
  python3 - "$f" <<'P'
import os,sys,subprocess,unicodedata as u
want=u.normalize('NFC',sys.argv[1])
real=[f for f in os.listdir('.') if u.normalize('NFC',f)==want]
print('OPEN',ascii(real)); subprocess.run(['open','-a','TextEdit',real[0]]) if real else None
P
  sleep 4; title; screencapture -x ~/w/s-$f.png
done
python3 - <<'P'
import os,unicodedata as u
for f in sorted(os.listdir('.')):
    print('FILE2',f.split('-')[0], 'NFC' if u.is_normalized('NFC',f) else 'NFD', ascii(f))
P
# the released watcher itself
curl -sL -o aw.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-arm64.dmg
hdiutil attach -nobrowse -quiet aw.dmg; A=$(ls -d /Volumes/*/ActivityWatch.app | head -1)
S=$(find "$A" -type f -name 'aw-server*' -perm +111 | head -3); echo "$S"
W=$(find "$A" -type f -name 'aw-watcher-window*' -perm +111); echo "$W"
R=$(echo "$S" | grep rust | head -1); [ -z "$R" ] && R=$(echo "$S" | head -1)
"$R" > server.log 2>&1 &
sleep 8
M=$(echo "$W" | grep -m1 -v macos)
"$M" > watcher.log 2>&1 &
sleep 5; open -a TextEdit "$(ls | grep '^cocoa' | head -1)"; sleep 12
curl -s localhost:5600/api/0/buckets/ ; for b in $(curl -s localhost:5600/api/0/buckets/ | python3 -c 'import json,sys; print(*json.load(sys.stdin))'); do echo "BUCKET $b"; curl -s "localhost:5600/api/0/buckets/$b/events?limit=6" | python3 -c 'import json,sys
for e in json.load(sys.stdin): print("EVENT",ascii(e["data"]))'; done
tail -5 server.log watcher.log
true
