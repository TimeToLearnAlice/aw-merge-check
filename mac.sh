# Approved heads on a Mac really renamed (scutil): window helper (aw-watcher-window#209) and Rust server (aw-server-rust#1069), next to the released v0.14.6
mkdir -p ~/w; cd ~/w; sw_vers | tr '\n' ' '; uname -m; ARCH=$(uname -m); [ $ARCH = arm64 ] && F=arm64 || F=x86_64
(curl -sfL -o r.dmg https://github.com/ActivityWatch/activitywatch/releases/download/v0.14.6/activitywatch-v0.14.6-macos-$F.dmg; mkdir -p m; yes | hdiutil attach -nobrowse -quiet -mountpoint $PWD/m r.dmg) &
(git init -q src; cd src; git fetch -q --depth 1 https://github.com/TimeToLearnAlice/aw-watcher-window 82a524e8774bfef04b9408b390c5b12fbb079914 && git checkout -q FETCH_HEAD && make build-swift && make test-swift; git log --format=%H -1) > helper.log 2>&1 &
(git init -q rs; cd rs; git fetch -q --depth 1 https://github.com/TimeToLearnAlice/aw-server-rust 177dbe0092f4a8dbf7e7ca683b1b2caedb7a3fee && git checkout -q FETCH_HEAD && mkdir -p aw-webui/dist && CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=0 cargo build --locked --bin aw-server; git log --format=%H -1) > server-build.log 2>&1 &
wait; tail -n 2 helper.log; tail -n 2 server-build.log
A=m/ActivityWatch.app; f() { find $A/ -type f -name $1 -perm +111 | head -1; }
mkdir b; cp "$(f aw-watcher-window-macos)" b/v0146; cp src/aw_watcher_window/aw-watcher-window-macos b/fix
for v in v0146 fix; do vtool -set-build-version macos 12.0 13.0 -replace -output b/$v-old b/$v 2>/dev/null; done; chmod +x b/*; for x in b/*; do codesign -fs - $x 2>/dev/null; done
W=$(f aw-watcher-window); K=$(f aw-watcher-afk); R=$(f aw-server-rust); echo "released: $W | $K | $R"
"$(f aw-server)" --port 5601 > s1.log 2>&1 &
[ -n "$R" ] && { "$R" --port 5602 --no-legacy-import --dbpath $PWD/d2 > s2.log 2>&1 & }
rs/target/debug/aw-server --port 5603 --no-legacy-import --dbpath $PWD/d3 > s3.log 2>&1 &
for p in 5601 5602 5603; do for i in $(seq 40); do curl -sf 127.0.0.1:$p/api/0/info > /dev/null && { echo "$p up"; break; }; sleep .5; done; done
open -a TextEdit; sleep 2
cat > look.py <<'P'
import json,sys,os,urllib.request as u,urllib.parse as p
n=sys.argv[1]; S={5601:'python v0.14.6',5602:'rust v0.14.6',5603:'rust #1069'}
def g(port,x):
    try: return json.load(u.urlopen(f'http://127.0.0.1:{port}/api/0/{x}'))
    except Exception as e: return {}
for port,s in S.items():
    bs=g(port,'buckets/'); r=[]
    for v in sorted(os.listdir('b')):
        k=f'{v}_{n}'; r.append(f"{v}: {len(g(port,'buckets/'+p.quote(k,safe='')+'/events')) if k in bs else 'no bucket'}{' DIED' if open(f'end-{v}-{port}').read().strip() not in ('143','15') else ''}")
    print(f"{n!r:16} {s:15} info {g(port,'info').get('hostname')!r:16} events "+', '.join(r))
P
for n in "plain-mac" "Test Mac" "Anna’s Mac #2" "What? Mac 100%"; do
  sudo scutil --set HostName "$n"; for i in $(seq 20); do [ "$(hostname)" = "$n" ] && break; sleep .2; done
  for port in 5601 5602 5603; do for x in b/*; do v=$(basename $x); ( "$x" http://127.0.0.1:$port "${v}_$n" "$n" aw-watcher-window > log-$v-$port 2>&1 & q=$!; (sleep 5; kill -TERM $q 2>/dev/null) & wait $q; echo $? > end-$v-$port ) 2>/dev/null & done; done; sleep 7; python3 look.py "$n"
done
echo "== the released watchers as they are, on a computer called Test Mac"; sudo scutil --set HostName "Test Mac"; sleep 1
for port in 5601 5602 5603; do "$W" --port $port > w-$port 2>&1 & "$K" --port $port > k-$port 2>&1 & done; sleep 12
for port in 5601 5602 5603; do echo "$port: $(curl -s 127.0.0.1:$port/api/0/buckets/ | python3 -c 'import json,sys;print([b for b in json.load(sys.stdin) if b.startswith("aw-watcher")])')"; grep -hiE "error|400|fatal" w-$port k-$port | cut -c1-160 | head -3; done
pkill -f aw-watcher; pkill -f aw-server; true
