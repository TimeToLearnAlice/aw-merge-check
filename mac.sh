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
echo "=== 1. broken exclude_titles, started three times like the app does, dialog closed after 8 s each time"
for n in 1 2 3; do "$M" --exclude-titles '(bank' > one$n.log 2>&1 & p=$!; sleep 8
 echo "start $n: windows: [$(wins)] watcher: $(alive $p)"; [ $n = 1 ] && screencapture -x pics/broken.png
 pkill -9 -P $p; sleep 1.5; echo "   dialog closed: $(alive $p)"; clean; done; grep -v '^ ' one1.log | tail -6
echo "=== 2. working config: is the dialog there, and does the watcher end when told to?"
"$M" > two.log 2>&1 & p=$!; sleep 11; echo "windows: [$(wins)] watcher: $(alive $p)"; screencapture -x pics/working.png
kill -TERM $p; sleep 4; echo "4 s after TERM: windows: [$(wins)] watcher: $(alive $p)"; clean
echo "=== 3. working config, the helper crashes while the dialog is open"
"$M" > three.log 2>&1 & p=$!; sleep 11; echo "windows: [$(wins)]"; pkill -ABRT -f aw-watcher-window-macos; sleep 4
echo "4 s after the crash: windows: [$(wins)] watcher: $(alive $p)"; clean; tail -5 three.log
echo "=== took $(el)"; ./win all | sort | uniq -c | head -20
