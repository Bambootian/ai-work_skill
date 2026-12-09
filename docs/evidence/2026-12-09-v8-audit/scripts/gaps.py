"""Count-only: how long the session sat idle before a bare 'continue' / progress-poll turn."""
import glob, io, json, os, statistics, sys
from datetime import datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
CONT = {"继续", "继续吧", "继续工程吧", "继续工程", "好的继续", "继续推进"}
def ts(s):
    try: return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception: return None
for logs in sys.argv[1:]:
    gaps = []; polls = 0; allgaps = []
    for fp in glob.glob(os.path.join(logs, "*.jsonl")):
        last_a = None
        with open(fp, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if len(line) > 3_000_000: continue
                isu = '"type":"user"' in line; isa = '"type":"assistant"' in line
                if not (isu or isa): continue
                try: j = json.loads(line)
                except Exception: continue
                if j.get("isSidechain"): continue
                t = ts(j.get("timestamp") or "")
                if j.get("type") == "assistant":
                    if t: last_a = t
                    continue
                if j.get("isMeta") or j.get("isCompactSummary"): continue
                c = (j.get("message") or {}).get("content")
                if isinstance(c, list):
                    if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c): continue
                    c = " ".join(str(b.get("text", "")) for b in c if isinstance(b, dict) and b.get("type") == "text")
                if not isinstance(c, str): continue
                c = c.strip()
                if not c or c.startswith(("<", "[")): continue
                if t and last_a:
                    g = (t - last_a).total_seconds() / 60
                    allgaps.append(g)
                    if c in CONT: gaps.append(g)
                    if "进度" in c and len(c) <= 12: polls += 1
    print("=" * 6, os.path.basename(os.path.normpath(logs))[-40:])
    if gaps:
        day = [g for g in gaps if g <= 240]; long = [g for g in gaps if g > 240]
        print(f"bare 'continue' turns: {len(gaps)}; idle before them: median {statistics.median(gaps):.0f} min; <=4h: {len(day)} turns totalling {sum(day)/60:.0f} h; >4h (overnight/away): {len(long)}")
    print(f"progress-poll turns: {polls}; all human turns with a measurable gap: {len(allgaps)}, median idle before any human turn {statistics.median(allgaps):.0f} min")
