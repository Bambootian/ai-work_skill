"""Count-only anatomy of workflow artifacts in a project repo.
usage: python -I -B anat.py <repo> <archive_rel> <since> <specs_rel> <decisions_rel> <logs_dir>
"""
import collections, glob, io, json, os, re, statistics, subprocess, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
repo, arch_rel, since, specs_rel, dec_rel, logs = sys.argv[1:7]
print("=" * 8, os.path.basename(repo))

# 1. bytes per section of archived change files
sec = collections.Counter(); nfiles = 0; notes_nonempty = 0; tasks_counts = []
arch = os.path.join(repo, arch_rel)
for name in sorted(os.listdir(arch)):
    if name[:10] < since: continue
    p = os.path.join(arch, name, "change.md")
    if not os.path.isfile(p): continue
    txt = open(p, encoding="utf-8", errors="replace").read(); nfiles += 1
    parts = re.split(r"^## +(.+)$", txt, flags=re.M)
    sec["(header)"] += len(parts[0].encode("utf-8"))
    for i in range(1, len(parts) - 1, 2):
        title = parts[i].strip().split("（")[0].split("(")[0].strip()[:14]
        body = parts[i + 1]
        sec[title] += len(body.encode("utf-8"))
        if title.startswith("注记") and len(body.strip()) > 80: notes_nonempty += 1
        if title.startswith("Tasks"): tasks_counts.append(len(re.findall(r"^- \[[ xX]\]", body, re.M)))
tot = sum(sec.values()) or 1
print(f"archived change files: {nfiles}; bytes by section:", "  ".join(f"{k}={v*100//tot}%" for k, v in sec.most_common(9)))
if tasks_counts:
    print(f"tasks per change: median={int(statistics.median(tasks_counts))} max={max(tasks_counts)};  changes with non-trivial failure notes: {notes_nonempty}/{nfiles}")

# 2. spec sizes
specs = glob.glob(os.path.join(repo, specs_rel, "*", "spec.md"))
sizes = sorted(((os.path.getsize(s), os.path.basename(os.path.dirname(s))) for s in specs), reverse=True)
print(f"main specs: {len(sizes)} files, total {sum(s for s, _ in sizes)//1024} KB; biggest: {[(n, s//1024) for s, n in sizes[:4]]} (KB)")

# 3. decision ids: where are they referenced
dec = os.path.join(repo, dec_rel)
if os.path.isfile(dec):
    dtxt = open(dec, encoding="utf-8", errors="replace").read()
    ids = sorted(set(re.findall(r"\bD(\d{1,3})\b", dtxt)), key=int)
    print(f"decisions file: {len(dtxt.encode('utf-8'))//1024} KB, distinct D ids: {len(ids)}")
    if ids:
        files = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", "ls-files", "*.md", "*.py", "*.json"],
                               capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
        ref_files = collections.defaultdict(set)
        for f in files:
            if not f or f.replace("\\", "/") == dec_rel.replace("\\", "/"): continue
            fp = os.path.join(repo, f)
            try:
                if os.path.getsize(fp) > 3_000_000: continue
                t = open(fp, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            kind = "rules" if f in ("CLAUDE.md",) else "spec" if f.endswith("spec.md") else "change" if "/changes/" in f else "code" if f.endswith(".py") else "other-doc"
            for m in set(re.findall(r"\bD(\d{1,3})\b", t)):
                ref_files[m].add((kind, f))
        nref = [len(ref_files.get(i, ())) for i in ids]
        b = collections.Counter("0" if n == 0 else "1" if n == 1 else "2-4" if n <= 4 else "5+" for n in nref)
        print("   referenced from N other files:", dict(b), "| cited in CLAUDE.md:", sum(1 for i in ids if any(k == "rules" for k, _ in ref_files.get(i, ()))),
              "| in a main spec:", sum(1 for i in ids if any(k == "spec" for k, _ in ref_files.get(i, ()))),
              "| in code:", sum(1 for i in ids if any(k == "code" for k, _ in ref_files.get(i, ()))))

# 4. human turns in session logs: length buckets and most common short ones
lens = []; short = collections.Counter(); per_day = collections.Counter()
for fp in glob.glob(os.path.join(logs, "*.jsonl")):
    with open(fp, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if len(line) > 3_000_000 or '"type":"user"' not in line: continue
            try: j = json.loads(line)
            except Exception: continue
            if j.get("isSidechain") or j.get("isMeta") or j.get("isCompactSummary"): continue
            c = (j.get("message") or {}).get("content")
            if isinstance(c, list):
                if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c): continue
                c = " ".join(str(b.get("text", "")) for b in c if isinstance(b, dict) and b.get("type") == "text")
            if not isinstance(c, str): continue
            c = c.strip()
            if not c or c.startswith(("<", "[")): continue
            lens.append(len(c)); per_day[(j.get("timestamp") or "")[:10]] += 1
            if len(c) <= 8: short[c] += 1
if lens:
    n = len(lens)
    print(f"human turns: {n} over {len(per_day)} days (median/day {int(statistics.median(per_day.values()))}); length: <=8 chars {sum(l <= 8 for l in lens)*100//n}%, 9-60 {sum(8 < l <= 60 for l in lens)*100//n}%, 61-300 {sum(60 < l <= 300 for l in lens)*100//n}%, >300 {sum(l > 300 for l in lens)*100//n}%")
    print("   most common very short turns:", [(k, v) for k, v in short.most_common(6) if v >= 4])
