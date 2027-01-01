import sys, json, re, glob, sqlite3, collections, os
d = sys.argv[1]; m = json.load(open(f"{d}/marks.json")); T0, T1 = m["T0"], m["T1"]
seen = collections.Counter(); S = []
for l in open(f"{d}/samples.txt"):
    a = re.match(r"(\d{13}) .*?Wakefulness=(\w+)(.*)", l)
    if not a: continue
    p = re.search(r" ([\w.]+)/", a[3]); S.append((int(a[1]), p[1] if p and a[2] == "Awake" else None))
for (t, p), (u, _) in zip(S, S[1:]):
    x, y = max(t, T0), min(u, T1)
    if y > x and p: seen[p] += (y - x) / 1000
cols = {"on screen": seen}
for dbf in sorted(glob.glob(f"{d}/*/sqlite*.db")):
    c = sqlite3.connect(dbf); n = collections.Counter()
    try: q = c.execute("select b.name, e.starttime, e.endtime, e.data from events e join buckets b on b.id=e.bucketrow where b.name like 'aw-watcher-android%'").fetchall()
    except Exception as e: print(dbf, e, c.execute("select name, sql from sqlite_master").fetchall()); continue
    for b, s, e, data in q:
        j = json.loads(data)
        if "package" not in j: continue
        x, y = max(s / 1e6, T0), min(e / 1e6, T1)
        if y > x: n[j["package"]] += (y - x) / 1000
    cols[dbf.split("/")[-2]] = n
    print(dbf, collections.Counter(r[0] for r in q))
print(f"{(T1-T0)/1000:.0f} s in all"); ks = list(cols); print(" " * 42 + "  ".join(f"{k:>14}" for k in ks))
for p in sorted({p for c in cols.values() for p in c}, key=lambda p: -seen[p]): print(f"{p[:42]:42}" + "  ".join(f"{c[p]:14.1f}" for c in cols.values()))
print(f"{'SUM':42}" + "  ".join(f"{sum(c.values()):14.1f}" for c in cols.values()))
