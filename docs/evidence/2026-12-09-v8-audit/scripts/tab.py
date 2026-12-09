import sys, csv, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
for name in sys.argv[1:]:
    try:
        rows = list(csv.DictReader(open(name, encoding="utf-8-sig"), delimiter="\t"))
    except FileNotFoundError:
        print(name, "MISSING"); continue
    n = len(rows); print(f"== {name}: {n} rows, {rows[0]['id'][:10]} .. {rows[-1]['id'][:10]}")
    for col in ("kind", "outbound", "silent", "gate"):
        c = collections.Counter(r[col].strip() for r in rows)
        print(f"   {col:8}", "  ".join(f"{k}={v} ({v*100//n}%)" for k, v in c.most_common()))
    x = collections.Counter((r["kind"].strip(), r["gate"].strip()) for r in rows)
    print("   kind x gate:", "  ".join(f"{k}/{g}={v}" for (k, g), v in sorted(x.items())))
    y = collections.Counter((r["kind"].strip(), r["silent"].strip()) for r in rows)
    print("   kind x silent:", "  ".join(f"{k}/{s}={v}" for (k, s), v in sorted(y.items())))
    z = collections.Counter((r["silent"].strip(), r["gate"].strip()) for r in rows)
    print("   silent x gate:", "  ".join(f"{s}/{g}={v}" for (s, g), v in sorted(z.items())))
    out = collections.Counter("send" in r["outbound"] or "spend" in r["outbound"] for r in rows)
    og = collections.Counter(r["gate"].strip() for r in rows if r["outbound"].strip() != "no")
    print(f"   outbound units: {out[True]}  their gate: {dict(og)}")
    fam = collections.Counter(r["outcome"].strip() for r in rows)
    print(f"   distinct outcome labels: {len(fam)}; biggest: {[c for _, c in fam.most_common(8)]}")
