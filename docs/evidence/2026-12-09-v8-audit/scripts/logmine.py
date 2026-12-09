"""Count-only mining of Claude Code session logs for one project directory.
usage: python -I -B logmine.py <logs_dir> [<logs_dir> ...]
Prints aggregate counts only; never prints message content.
"""
import collections, glob, io, json, os, re, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


def cat(path):
    p = (path or "").replace("\\", "/").lower()
    if not p: return "none"
    if "/.claude/skills/" in p or "/my-work-skill/" in p:
        m = re.search(r"/skills/([^/]+)/([^/]+)$", p)
        return "skill:" + (m.group(1) + "/" + m.group(2) if m else "other")
    if p.endswith("/backlog.md"): return "backlog"
    if p.endswith("/claude.md") or p.endswith("/agents.md"): return "rules(CLAUDE.md)"
    if p.endswith("decisions.md"): return "decisions"
    if "watchlist" in p: return "watchlist"
    if "/retros/" in p: return "retros"
    if "/changes/archive/" in p: return "change-archived"
    if "/changes/" in p and p.endswith(".md"): return "change-active"
    if "/specs/" in p and p.endswith("spec.md"): return "main-spec"
    if p.endswith("/architecture.md"): return "ARCHITECTURE"
    if "lessons.md" in p or "handoff.md" in p: return "handoff/lessons"
    if "/docs/notes/" in p: return "notes"
    if "/tests/" in p or p.split("/")[-1].startswith("test_"): return "tests"
    if re.search(r"/(src|pipeline|scripts)/", p) and p.endswith((".py", ".js", ".ts")): return "product-code"
    return "other"


for logs in sys.argv[1:]:
    files = sorted(glob.glob(os.path.join(logs, "*.jsonl")))
    reads = collections.Counter(); writes = collections.Counter(); greps = collections.Counter()
    tools = collections.Counter(); skills = collections.Counter(); bash_kw = collections.Counter()
    compacts = 0; human_turns = 0; ask_user = 0; sessions = 0; days = set()
    tok_main = collections.Counter(); tok_side = collections.Counter(); agent_calls = 0
    hook_hits = collections.Counter(); models = collections.Counter()
    per_session_compacts = []
    for fp in files:
        sessions += 1; c_here = 0
        with open(fp, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if len(line) > 3_000_000:
                    continue
                if '"compact' in line or '"isCompactSummary":true' in line:
                    if '"isCompactSummary":true' in line or '"subtype":"compact_boundary"' in line:
                        compacts += 1; c_here += 1
                for key in ("warn-backlog-size", "block-unsafe-test", "warn-destructive-git"):
                    if key in line and '"hook' in line.lower():
                        hook_hits[key] += 1
                if '"type":"user"' not in line and '"type":"assistant"' not in line:
                    continue
                try:
                    j = json.loads(line)
                except Exception:
                    continue
                ts = j.get("timestamp") or ""
                if ts: days.add(ts[:10])
                side = bool(j.get("isSidechain"))
                msg = j.get("message") or {}
                content = msg.get("content")
                if j.get("type") == "user":
                    if not side and isinstance(content, str) and not j.get("isMeta") and not j.get("isCompactSummary"):
                        if not content.lstrip().startswith(("<", "[")):
                            human_turns += 1
                    elif not side and isinstance(content, list):
                        if any(isinstance(b, dict) and b.get("type") == "text" and not str(b.get("text", "")).lstrip().startswith(("<", "[")) for b in content) \
                                and not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content) and not j.get("isMeta"):
                            human_turns += 1
                    continue
                u = msg.get("usage") or {}
                tgt = tok_side if side else tok_main
                tgt["out"] += u.get("output_tokens", 0) or 0
                tgt["in"] += (u.get("input_tokens", 0) or 0) + (u.get("cache_creation_input_tokens", 0) or 0)
                tgt["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
                if msg.get("model"): models[msg["model"]] += 1
                if not isinstance(content, list): continue
                for b in content:
                    if not isinstance(b, dict) or b.get("type") != "tool_use": continue
                    name = b.get("name", "?"); inp = b.get("input") or {}
                    tools[name] += 1
                    if name == "Read": reads[cat(inp.get("file_path"))] += 1
                    elif name in ("Edit", "Write", "MultiEdit", "NotebookEdit"): writes[cat(inp.get("file_path"))] += 1
                    elif name in ("Grep", "Glob"): greps[cat(inp.get("path") or inp.get("glob") or "")] += 1
                    elif name == "Skill": skills[str(inp.get("skill"))] += 1
                    elif name in ("Agent", "Task"): agent_calls += 1
                    elif name == "AskUserQuestion": ask_user += 1
                    elif name in ("Bash", "PowerShell"):
                        cmd = str(inp.get("command", ""))
                        for kw, lab in (("codex exec", "codex exec"), ("claude -p", "claude -p"), ("git commit", "git commit"),
                                        ("mutation_check", "mutation_check"), ("pytest", "pytest"), ("git worktree", "git worktree"),
                                        ("decisions.md", "bash:decisions.md"), ("backlog.md", "bash:backlog.md"), ("watchlist", "bash:watchlist"),
                                        ("spec.md", "bash:spec.md"), ("dispatch-prompt", "bash:dispatch-prompt")):
                            if kw in cmd: bash_kw[lab] += 1
        per_session_compacts.append(c_here)
    print("=" * 8, os.path.basename(os.path.normpath(logs)))
    print(f"session files={sessions}  active days={len(days)} ({min(days) if days else '-'}..{max(days) if days else '-'})  human turns={human_turns}  AskUserQuestion={ask_user}")
    print(f"compactions={compacts}  per session: max={max(per_session_compacts or [0])}  sessions with >=1: {sum(1 for c in per_session_compacts if c)}")
    print("models (assistant msgs):", dict(models.most_common(6)))
    print(f"tokens main: out={tok_main['out']:,} in+cache_write={tok_main['in']:,} cache_read={tok_main['cache_read']:,}")
    print(f"tokens sidechain(subagents): out={tok_side['out']:,} in+cache_write={tok_side['in']:,} cache_read={tok_side['cache_read']:,}")
    print("tool calls:", dict(tools.most_common(14)))
    print("Skill invocations:", dict(skills.most_common(12)), "| Agent/Task calls:", agent_calls)
    print("bash keywords:", dict(bash_kw.most_common()))
    print("hook mentions:", dict(hook_hits))
    cats = sorted(set(reads) | set(writes) | set(greps), key=lambda c: -(reads[c] + writes[c] + greps[c]))
    print(f"{'artifact':28}{'Read':>7}{'Grep/Glob':>10}{'Edit/Write':>11}")
    for c in cats:
        if reads[c] + writes[c] + greps[c] >= 3:
            print(f"{c:28}{reads[c]:>7}{greps[c]:>10}{writes[c]:>11}")
