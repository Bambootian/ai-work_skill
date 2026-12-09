"""Read-only mining of a project's git history and archived change files.
usage: python -I -B mine.py <repo> <archive_dir_rel> <since> <out_extract>
"""
import os, re, subprocess, sys, collections, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
repo, arch_rel, since, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]


def git(*a):
    return subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *a],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


# ---- 1. commit breakdown -------------------------------------------------
raw = git("log", f"--since={since}", "--format=@@%H|%cs|%s", "--name-only")
commits = []
for blk in raw.split("@@")[1:]:
    lines = [l for l in blk.split("\n") if l.strip()]
    h, d, s = lines[0].split("|", 2)
    commits.append((h, d, s, lines[1:]))
print(f"commits since {since}: {len(commits)}")


def bucket(f):
    f = f.replace("\\", "/")
    if f == "backlog.md": return "backlog"
    if f in ("CLAUDE.md", "AGENTS.md"): return "rules"
    if "/changes/" in f: return "change-files"
    if f.endswith("decisions.md"): return "decisions"
    if "watchlist" in f: return "watchlist"
    if "/retros/" in f: return "retros"
    if "/specs/" in f and f.endswith("spec.md"): return "spec"
    if f.startswith("tests/") or "/tests/" in f: return "tests"
    if f.startswith(("pipeline/", "src/", "scripts/", "cli.py", "skills/")): return "product"
    if "/notes/" in f: return "notes"
    if f.startswith(("docs/", "openspec/")): return "other-docs"
    if f.startswith(("validation/", "runs/", "baselines/", "data/")): return "run-artifacts"
    return "other"


PROCESS = {"backlog", "rules", "change-files", "decisions", "watchlist", "retros"}
combo = collections.Counter()
only_process = only_docs = touches_product = touches_tests = 0
bucket_commits = collections.Counter()
for h, d, s, files in commits:
    bs = {bucket(f) for f in files}
    for b in bs: bucket_commits[b] += 1
    if bs and bs <= PROCESS: only_process += 1
    if bs and bs <= PROCESS | {"notes", "other-docs", "spec"}: only_docs += 1
    if "product" in bs: touches_product += 1
    if "tests" in bs: touches_tests += 1
n = len(commits) or 1
print(f"only process files (backlog/rules/change-files/decisions/watchlist/retros): {only_process} ({only_process*100/n:.1f}%)")
print(f"only docs of any kind (process + notes + other docs + spec): {only_docs} ({only_docs*100/n:.1f}%)")
print(f"touch product code: {touches_product} ({touches_product*100/n:.1f}%)   touch tests: {touches_tests} ({touches_tests*100/n:.1f}%)")
print("commits touching each bucket:", dict(bucket_commits.most_common()))
pref = collections.Counter(re.split(r"[(:]", s, 1)[0].strip()[:14] for _, _, s, _ in commits)
print("commit subject prefixes:", dict(pref.most_common(10)))

# ---- 2. size history of always-loaded files --------------------------------
for f in ("CLAUDE.md", "backlog.md"):
    hist = git("log", f"--since={since}", "--reverse", "--format=%H %cs", "--", f).split("\n")
    hist = [x.split() for x in hist if x.strip()]
    if not hist: continue
    pick = [hist[0]] + hist[len(hist)//4::max(1, len(hist)//4)] + [hist[-1]]
    seen, pts = set(), []
    for h, d in pick:
        if h in seen: continue
        seen.add(h)
        sz = git("cat-file", "-s", f"{h}:{f}").strip()
        pts.append(f"{d}:{sz}")
    print(f"{f} size over time ({len(hist)} commits):", "  ".join(pts))

# ---- 3. compact extract of archived change files ----------------------------
arch = os.path.join(repo, arch_rel)
rows = []
KEYS = ("Route:", "主线:", "- Outcome:", "- Verify:", "- Critic:", "- Gate:", "- Decided:")
for name in sorted(os.listdir(arch)):
    if name[:10] < since: continue
    p = os.path.join(arch, name, "change.md")
    if not os.path.isfile(p):
        p2 = os.path.join(arch, name)
        if os.path.isfile(p2) and p2.endswith(".md"): p = p2
        else: continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    got = {}
    for line in txt.split("\n"):
        for k in KEYS:
            if line.startswith(k) and k not in got:
                got[k] = line[len(k):].strip()[:230]
    why = re.search(r"## Why\n(.*?)(?:\n## |\Z)", txt, re.S)
    close = re.search(r"## Close\n(.*)\Z", txt, re.S)
    ctext = close.group(1) if close else ""
    exit_state = re.search(r"(DONE-ungated|DONE|BLOCKED|SPLIT|WITHDRAWN)", ctext)
    nblock = len(re.findall(r"blocking", ctext))
    ndec = len(re.findall(r"^\s*[-0-9.]+ .*", (re.search(r"- Decided:(.*?)(?:\n- [A-Z]|\n## )", txt, re.S) or [None, ""])[1], re.M))
    rows.append("\n".join([
        f"### {name}  (bytes={len(txt.encode('utf-8'))}, close_mentions_blocking={nblock}, exit={exit_state.group(1) if exit_state else '?'})",
        *(f"{k} {got.get(k, '-')}" for k in KEYS[:6]),
        "Why: " + (why.group(1).strip().replace("\n", " ")[:260] if why else "-"),
    ]))
open(out, "w", encoding="utf-8").write("\n\n".join(rows))
sizes = [int(re.search(r"bytes=(\d+)", r).group(1)) for r in rows]
print(f"archived change files extracted: {len(rows)}  -> {out}  ({os.path.getsize(out)} bytes)")
if sizes:
    sizes.sort()
    print(f"change.md bytes: median {sizes[len(sizes)//2]}, p90 {sizes[int(len(sizes)*0.9)]}, total {sum(sizes)}")
days = collections.Counter(r[4:14] for r in rows)
print(f"active days: {len(days)}, max per day {max(days.values()) if days else 0}")
