import sys, re, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
for name in sys.argv[1:]:
    recs = open(name, encoding="utf-8").read().split("\n\n")
    n = len(recs); waived = codex = unclear = 0; fam = collections.Counter(); blk = 0; days = set()
    for r in recs:
        g = re.search(r"^- Gate: (.*)$", r, re.M)
        gl = g.group(1) if g else ""
        if gl.startswith("免") or gl.startswith("**免") or gl.startswith("无"): waived += 1
        elif not gl or gl == "-": unclear += 1
        if "Codex" in gl or "codex" in gl: codex += 1
        m = re.search(r"^主线: (.*)$", r, re.M)
        lab = re.sub(r"[（(].*", "", m.group(1))[:9] if m else "?"
        fam[lab] += 1
        b = re.search(r"close_mentions_blocking=(\d+)", r)
        if b and int(b.group(1)) > 0: blk += 1
        days.add(r[4:14])
    print(f"{name}: n={n}  gate waived={waived} ({waived*100//n}%)  gate line missing={unclear}  gate mentions Codex={codex}  close mentions blocking={blk}  active days={len(days)}  per day={n/len(days):.1f}")
    top = fam.most_common(8)
    print("   distinct mainline labels:", len(fam), "| units under the 8 biggest labels:", [c for _, c in top], "=", sum(c for _, c in top))
