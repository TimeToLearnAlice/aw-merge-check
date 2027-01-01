# Which computer names does the macOS window helper survive? Released v0.14.6 and v0.13.2, and the fix;
# "-old": the same binary labelled as built with the macOS 13 SDK, which switches the old URL parser on
H=$PWD; mkdir -p ~/w; cd ~/w; sw_vers | tr '\n' ' '; uname -m
ARCH=$(uname -m); [ $ARCH = arm64 ] && F=arm64 || F=x86_64
get() { curl -sfL -o $1.dmg https://github.com/ActivityWatch/activitywatch/releases/download/$1/activitywatch-$1-macos-$2.dmg; mkdir -p m-$1; yes | hdiutil attach -nobrowse -quiet -mountpoint $PWD/m-$1 $1.dmg; }
get v0.14.6 $F & get v0.13.2 x86_64 &
(git clone -q -b fix/macos-computer-name-with-space https://github.com/TimeToLearnAlice/aw-watcher-window src && cd src && make build-swift && make test-swift; git log --oneline | head -2) > build.log 2>&1 &
wait; tail -4 build.log
mkdir -p b; for v in v0.14.6 v0.13.2; do f=$(find m-$v/ActivityWatch.app/ -name aw-watcher-window-macos -type f | head -1); cp "$f" b/$v; done; cp src/aw_watcher_window/aw-watcher-window-macos b/fix
[ $ARCH = arm64 ] && ! arch -x86_64 true 2>/dev/null && rm -f b/v0.13.2
for v in v0.14.6 fix; do vtool -set-build-version macos 12.0 13.0 -replace -output b/$v-old b/$v; done; chmod +x b/*; for f in b/*; do codesign -fs - $f 2>/dev/null; echo "$f $(vtool -show-build $f | grep -E 'minos|sdk|version' | tr -s ' \n' ' ')"; done
A=m-v0.14.6/ActivityWatch.app; S=$(find $A/ -type f -name aw-server -perm +111 | head -1); W=$(find $A/ -type f -name aw-watcher-window -perm +111 | head -1)
"$S" > server.log 2>&1 & for i in $(seq 40); do curl -sf localhost:5600/api/0/info > /dev/null && break; sleep 1; done
open -a TextEdit; sleep 2
cat > look.py <<'P'
import json,sys,urllib.request as u,urllib.parse as p,os
n=sys.argv[1]; g=lambda x: json.load(u.urlopen('http://localhost:5600/api/0/'+x)); bs=g('buckets/')
for v in sorted(os.listdir('b')):
    k=f'{v}_{n}'; end=open(f'end-{v}').read().strip(); err=[l for l in open(f'log-{v}',errors='replace') if 'rror' in l or 'ailed' in l]
    got=len(g('buckets/'+p.quote(k,safe='')+'/events')) if k in bs else None
    print(f"{n!r:16} {v:12} {'recorded '+str(got)+' events' if got else 'NOTHING':20} {end:22} {err[0].strip()[-170:] if err and not got else ''}")
P
for n in "plain" "Test Mac" "Anna’s Mac" "Jürgens-Mac" "Mac #2" "What? Mac" "Mac 100%" "Mac 50%25"; do
  for f in b/*; do v=$(basename $f); ( "$f" http://localhost:5600 "${v}_$n" "$n" aw-watcher-window > log-$v 2>&1 & q=$!; (sleep 5; kill -TERM $q 2>/dev/null) & wait $q; r=$?; case $r in 143|15) echo "ran until stopped";; *) echo "DIED, status $r";; esac > end-$v ) 2>/dev/null & done; sleep 6.5; python3 look.py "$n"
done
echo "== stray buckets"; curl -s localhost:5600/api/0/buckets/ | python3 -c 'import json,sys;print([b for b in json.load(sys.stdin)])'
echo "== the whole released watcher, computer really renamed"
for n in "plain-mac" "Test Mac" "Anna’s Mac #2"; do sudo scutil --set HostName "$n"; python3 -c 'import socket;print("python says:",repr(socket.gethostname()))'
 (time "$W") > w.log 2>&1 & sleep 7; echo "buckets: $(curl -s localhost:5600/api/0/buckets/ | python3 -c 'import json,sys;print([b for b in json.load(sys.stdin) if b.startswith("aw-watcher-window")])')"; pkill -f MacOS/aw-watcher-window; pkill -f aw-watcher-window-macos; grep -iE 'error|fatal' w.log | head -3; done
pkill -f aw-server; true
