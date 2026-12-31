import json, sys, datetime as dt, urllib.request as u
name = sys.argv[1]; B = "http://localhost:5600/api/0/buckets/"
ev = []
for b in json.load(u.urlopen(B)):
    if "window" in b:
        for e in json.load(u.urlopen(f"{B}{b}/events?limit=2000")):
            t = dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp()
            ev.append((t, t + e["duration"], e["data"].get("app"), e["data"].get("title")))
ev.sort()
truth = [l.rstrip("\n").split("\t") for l in open("truth.tsv")]
steps = [l.rstrip("\n").split("\t") for l in open("steps.tsv")]
print(f"EVENTS {name} {len(ev)}  TRUTH {len(truth)}")
print(f"RESULT {'version':10}{'app':17}{'in front':>9}{'right app':>10}{'no title':>9}{'wrong app':>10}{'nothing':>8}   recorded")
for app, a, z in steps:
    a, z = float(a), float(z); n = ok = blank = wrong = none = 0; seen = []
    for r in truth:
        t = float(r[0])
        if not a <= t <= z or r[1] != app: continue
        n += 1
        hit = [e for e in ev if e[0] <= t <= e[1]]
        if not hit: none += 1; continue
        e = hit[-1]
        if e[2] == app: ok += 1; blank += not e[3]
        else: wrong += 1
    for e in ev:
        if e[1] >= a and e[0] <= z: seen.append(f"{e[0]-a:.1f}+{e[1]-e[0]:.1f} {e[2]}|{(e[3] or '')[:22]}")
    s = lambda x: f"{x*0.2:.1f}s"
    print(f"RESULT {name[:9]:10}{app:17}{s(n):>9}{s(ok):>10}{s(blank):>9}{s(wrong):>10}{s(none):>8}   " + "; ".join(seen))
