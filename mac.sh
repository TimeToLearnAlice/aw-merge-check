V=$1; H=$PWD; mkdir -p ~/w/pics; cd ~/w; sw_vers | tr '\n' ' '; echo
swiftc $H/win.swift -o win & 
if [ $V = released ]; then
  curl -sfL -o aw.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-arm64.dmg
  yes | hdiutil attach -nobrowse -quiet aw.dmg; A=$(ls -d /Volumes/*/ActivityWatch.app | head -1); M=$(find "$A" -type f -name aw-watcher-window -perm +111 | head -1)
else
  (git clone -q -b fix/permission-dialog-after-start https://github.com/TimeToLearnAlice/aw-watcher-window src && cd src && git log --oneline -1 && make build-swift && python3 -m venv ~/v && ~/v/bin/pip -q install . pyinstaller && PATH=~/v/bin:$PATH make package) > build.log 2>&1 || tail -30 build.log
  M=$(find ~/w/src/dist -type f -name aw-watcher-window -perm +111 | head -1)
fi
wait %1; echo "watcher: $M"
echo "before: $(./win ax)"; sudo tccutil reset Accessibility; echo "after reset: $(./win ax)"
if ./win ax | grep -q true; then for d in "/Library/Application Support/com.apple.TCC/TCC.db" "$HOME/Library/Application Support/com.apple.TCC/TCC.db"; do sudo sqlite3 "$d" "delete from access where service='kTCCServiceAccessibility'"; done; sudo pkill tccd; sleep 2; echo "after delete: $(./win ax)"; fi
t0=$(date +%s); el() { echo $(( $(date +%s) - t0 ))s; }
alive() { kill -0 $1 2>/dev/null && echo "STILL RUNNING" || { wait $1; echo "ended, status $?"; }; }
wins() { ./win | sort | uniq -c | tr '\n' ';'; }
clean() { pkill -9 -f aw-watcher-window; sleep 1; }
echo "=== 1. broken exclude_titles, started three times like the app does"
for n in 1 2 3; do "$M" --exclude-titles '(bank' > one$n.log 2>&1 & p=$!
 for i in $(seq 20); do sleep 1; [ -n "$(./win)" ] && break; done; sleep 1
 echo "start $n: after ${i} s: windows: [$(wins)] watcher: $(alive $p)"; screencapture -x pics/broken$n.png; pgrep -fl aw-watcher-window | cut -c1-150
 pkill -9 -P $p; sleep 2; echo "   dialog closed: windows: [$(wins)] $(alive $p)"; clean; done; tail -4 one2.log
echo "=== took $(el)"; ./win all | sort | uniq -c | head -20
