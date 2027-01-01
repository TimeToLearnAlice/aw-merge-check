# $1 watchers: the released away and window watchers, whole, on a Mac really called "Test Mac", against three servers. $1 join: #209 with #207 and #208
mkdir -p ~/w; cd ~/w; sw_vers | tr '\n' ' '; uname -m; ARCH=$(uname -m); [ $ARCH = arm64 ] && F=arm64 || F=x86_64
if [ "$1" = join ]; then
  git clone -q -b join/window-209-207-208 https://github.com/TimeToLearnAlice/aw-merge-check src; cd src; git log --format=%H -1
  (python3 -m venv v && v/bin/pip -q install -e . pytest) > pip.log 2>&1 & make build-swift > build.log 2>&1; echo "build $?"; make test-swift 2>&1 | tail -3; wait; tail -2 pip.log
  v/bin/python -m pytest -q 2>&1 | tail -15; exit 0
fi
(curl -sfL -o r.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-$F.dmg; mkdir -p m; yes 2>/dev/null | hdiutil attach -nobrowse -quiet -mountpoint $PWD/m r.dmg) &
(git init -q rs; cd rs; git fetch -q --depth 1 https://github.com/TimeToLearnAlice/aw-server-rust 177dbe0092f4a8dbf7e7ca683b1b2caedb7a3fee && git checkout -q FETCH_HEAD && mkdir -p aw-webui/dist && CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=0 cargo build --locked --bin aw-server; git log --format=%H -1) > build.log 2>&1 &
wait; tail -n 2 build.log; A=m/ActivityWatch.app; f() { find $A/ -type f -name $1 -perm +111 | head -1; }
W=$(f aw-watcher-window); K=$(f aw-watcher-afk); R=$(f aw-server-rust); L="$HOME/Library/Logs/activitywatch"
sudo scutil --set HostName "Test Mac"; sleep 1; hostname; open -a TextEdit
"$(f aw-server)" --port 5601 > s1.log 2>&1 & "$R" --port 5602 --no-legacy-import --dbpath $PWD/d2 > s2.log 2>&1 & rs/target/debug/aw-server --port 5603 --no-legacy-import --dbpath $PWD/d3 > s3.log 2>&1 &
for p in 5601 5602 5603; do for i in $(seq 60); do curl -sf 127.0.0.1:$p/api/0/info > /dev/null && { echo "$p up"; break; }; sleep .5; done; done
"$W" --help 2>&1 | head -12; "$K" --help 2>&1 | head -8
b() { curl -s 127.0.0.1:$1/api/0/buckets/ | python3 -c 'import json,sys;print(list(json.load(sys.stdin)))'; }
# one watcher at a time (each may allow one instance only), up to 40 s for the servers that should record
for x in "$K" "$W"; do for p in 5601 5602 5603; do n=$(basename "$x"); ( exec "$x" --host 127.0.0.1 --port $p ) > $n-$p.log 2>&1 & q=$!; for i in $(seq 40); do [ "$(b $p | grep -c $n)" = 1 ] && break; [ $p = 5602 ] && [ $i = 20 ] && break; sleep 1; done; sleep 3; kill -0 $q 2>/dev/null && a=running || a=exited; echo "$n on $p after $i s ($a): $(b $p)"; grep -iE "error|400|fatal|invalid" $n-$p.log | cut -c1-170 | sort | uniq -c | head -3; [ -s $n-$p.log ] || echo "(no output)"; kill $q 2>/dev/null; pkill -f aw-watcher-window-macos; sleep 1; done; done
for p in 5601 5602 5603; do for k in afk window; do echo "$p $k events: $(curl -s "127.0.0.1:$p/api/0/buckets/aw-watcher-${k}_Test%20Mac/events" | cut -c1-170)"; done; done
pkill -f aw-server; true
