set -x; H=$PWD; V=$1; T=$2; mkdir -p ~/w; cd ~/w; cp $H/*.swift $H/judge.py .
(swiftc truth.swift -o truth; swiftc odd.swift -o odd
 for m in SlowStart StartLong LateWindow LateRegular Splash Loading LoadLong BusyFront BusyLong Hang; do mkdir -p $m.app/Contents/MacOS; cp odd $m.app/Contents/MacOS/$m
 printf '<?xml version="1.0"?><plist version="1.0"><dict><key>CFBundleExecutable</key><string>%s</string><key>CFBundleName</key><string>%s</string><key>CFBundleIdentifier</key><string>test.%s</string><key>CFBundlePackageType</key><string>APPL</string></dict></plist>' $m $m $m > $m.app/Contents/Info.plist; codesign -fs - $m.app; done; cp odd BareGame) > apps.log 2>&1 &
R=$V; case $V in v*) ;; *) R=v0.14.6;; esac
F=activitywatch-$R-macos-arm64.dmg; case $R in v0.12*|v0.13*) F=activitywatch-$R-macos-x86_64.dmg;; esac
curl -sfL -o aw.dmg https://github.com/ActivityWatch/activitywatch/releases/download/$R/$F &
case $V in v*) ;; *) (git clone -q https://github.com/${REPO:-ActivityWatch}/aw-watcher-window src && cd src && { git checkout -q $V || { git fetch -q https://github.com/TimeToLearnAlice/aw-watcher-window $V && git checkout -q FETCH_HEAD; }; } && { [ -z "$T" ] || { sed -i '' "s/^    RunLoop.main.run()/    AXUIElementSetMessagingTimeout(AXUIElementCreateSystemWide(), $T); RunLoop.main.run()/" aw_watcher_window/macos.swift && git diff; }; } && make build-swift && python3 -m venv ~/v && ~/v/bin/pip -q install . && cp aw_watcher_window/aw-watcher-window-macos $(cd / && ~/v/bin/python -c 'import aw_watcher_window,os;print(os.path.dirname(aw_watcher_window.__file__))')/) > build.log 2>&1 & esac
wait; tail -5 apps.log build.log; grep -n MessagingTimeout src/aw_watcher_window/macos.swift; grep MessagingTimeout src/aw_watcher_window/macos.swift; sw_vers
yes | hdiutil attach -nobrowse -quiet aw.dmg; A=$(ls -d /Volumes/*/ActivityWatch.app | head -1)
S=$(find "$A" -type f -name aw-server-rust -perm +111 | head -1); [ -n "$S" ] || S=$(find "$A" -type f -name aw-server -perm +111 | head -1)
M=$(find "$A" -type f -name aw-watcher-window -perm +111 | head -1); echo "$S | $M"
case $V in v*) ;; *) M=~/v/bin/aw-watcher-window;; esac
"$S" > server.log 2>&1 & 
for i in $(seq 30); do curl -sf localhost:5600/api/0/info && break; sleep 1; done
open -a TextEdit; ./truth > truth.tsv 2> /dev/null & sleep 1
"$M" > w.log 2>&1 & for i in $(seq 40); do curl -s localhost:5600/api/0/buckets/ | grep -q aw-watcher-window && break; sleep 1; done; sleep 3
now() { python3 -c 'import time;print(time.time())'; }
one() { if [ "$1" = Hang ]; then open -g Hang.app & sleep 3; fi; a=$(now); if [ "$1" = BareGame ]; then ./BareGame > /dev/null 2>&1 & elif [ -d "$1.app" ]; then open "$1.app" & else open -a "$1" & fi; case $1 in LoadLong|BusyLong) sleep 12;; *) sleep 7;; esac; printf '%s\t%s\t%s\n' "$1" $a $(now) >> steps.tsv; pkill -9 -x "$1"; sleep 1.3; }
away() { open "$1.app" & sleep 2; open -a TextEdit; a=$(now); sleep 6; printf 'TextEdit\t%s\t%s\n' $a $(now) >> steps.tsv; pkill -9 -x "$1"; sleep 1.5; }
for x in LoadLong StartLong LoadLong StartLong; do away $x; done
for x in SlowStart Hang; do one $x; done
open -a TextEdit; sleep 3; set +x
echo "== watcher log"; tail -40 w.log; ls ~/Library/Logs/activitywatch/* ; python3 judge.py ${T:+T$T-}$V
pkill truth; pkill -f aw-server; pkill -f aw-watcher; true
