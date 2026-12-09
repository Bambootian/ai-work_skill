"""Second pass, count-only: shell-level reads of workflow artifacts, and per-session context size.
usage: python -I -B logmine2.py <logs_dir> [...]
"""
import collections, glob, io, json, os, re, statistics, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
TARGETS = {
    "decisions": r"decisions\.md", "watchlist": r"watchlist", "backlog": r"backlog\.md",
    "main-spec": r"spec\.md", "change-archived": r"changes/archive", "lessons": r"lessons\.md",
    "retros": r"retros/", "dispatch-prompt": r"dispatch-prompt",
}
READ_VERB = re.compile(r"\b(grep|rg|cat|head|tail|sed\s+-n|awk|wc|less|findstr|Get-Content|Select-String|gc|sls|type)\b", re.I)
WRITE_VERB = re.compile(r"(>>|\bgit\s+(add|commit|mv)\b|Set-Content|Add-Content|Out-File|\bsed\s+-i\b|\btee\b)", re.I)

for logs in sys.argv[1:]:
    shell_read = collections.Counter(); shell_commit = collections.Counter(); shell_sizecheck = 0
    peaks = []; turns_per_session = []; d_lookups = 0
    for fp in sorted(glob.glob(os.path.join(logs, "*.jsonl"))):
        peak = 0; n = 0
        with open(fp, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if len(line) > 3_000_000 or '"type":"assistant"' not in line:
                    continue
                try:
                    j = json.loads(line)
                except Exception:
                    continue
                msg = j.get("message") or {}
                u = msg.get("usage") or {}
                ctx = (u.get("input_tokens", 0) or 0) + (u.get("cache_read_input_tokens", 0) or 0) + (u.get("cache_creation_input_tokens", 0) or 0)
                if ctx: peak = max(peak, ctx); n += 1
                content = msg.get("content")
                if not isinstance(content, list): continue
                for b in content:
                    if not isinstance(b, dict) or b.get("type") != "tool_use" or b.get("name") not in ("Bash", "PowerShell"):
                        continue
                    cmd = str((b.get("input") or {}).get("command", ""))
                    if "wc -c" in cmd and "backlog.md" in cmd: shell_sizecheck += 1
                    for seg in re.split(r"&&|;|\n", cmd):
                        for lab, pat in TARGETS.items():
                            if not re.search(pat, seg): continue
                            if WRITE_VERB.search(seg) and not READ_VERB.search(seg): shell_commit[lab] += 1
                            elif READ_VERB.search(seg):
                                shell_read[lab] += 1
                                if lab == "decisions" and re.search(r"\bD\d{2,3}\b", seg): d_lookups += 1
        if n: peaks.append(peak); turns_per_session.append(n)
    print("=" * 8, os.path.basename(os.path.normpath(logs)))
    print("shell READ-type segments  :", dict(shell_read.most_common()))
    print("shell WRITE/commit segments:", dict(shell_commit.most_common()))
    print(f"`wc -c backlog.md` checks: {shell_sizecheck}   decisions lookups by D-number: {d_lookups}")
    if peaks:
        peaks.sort()
        print(f"peak context per session (tokens): median={int(statistics.median(peaks)):,}  p90={peaks[int(len(peaks)*0.9)-1]:,}  max={peaks[-1]:,}  sessions>200k: {sum(p > 200_000 for p in peaks)}/{len(peaks)}  >500k: {sum(p > 500_000 for p in peaks)}")
        print(f"assistant messages per session: median={int(statistics.median(turns_per_session))}  max={max(turns_per_session)}")
