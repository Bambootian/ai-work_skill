"""Workflow cost readout for one project. Prints counts only, never content.

usage:
  python -I -B readout.py <project-repo> [--since YYYY-MM-DD] [--until YYYY-MM-DD]
         [--log-since YYYY-MM-DD] [--logs DIR] [--product PREFIX,PREFIX,...]
         [--phrase TEXT]... [--json OUT.json] [--baseline OLD.json]

Reads the project's git history, its archived change files, its always-loaded
files and the Claude Code session logs of that project. Defaults: the last 28
days; the logs directory is derived from the repo path under ~/.claude/projects.
--phrase counts human turns that contain TEXT (the count only).
--json stores the numbers; --baseline prints old -> new for the tracked ones.

Limits: Claude Code logs only, and Claude Code deletes session logs after 30
days by default, so a baseline has to be stored with --json when it is taken
and windows are compared per week; subagent tokens are not counted; short
human turns ("continue", progress polls) are matched literally, so reworded
ones are missed; the product-code share depends on --product.
"""
import argparse
import collections
import glob
import io
import json
import math
import os
import re
import statistics
import subprocess
import sys
from datetime import date, datetime, timedelta

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PROCESS = {"backlog", "rules", "change-files", "decisions", "watchlist", "retros"}
DEFAULT_PRODUCT = "pipeline/,src/,scripts/,cli.py,skills/"
CONTINUE = {"继续", "继续吧", "继续工程吧", "继续工程", "好的继续", "继续推进"}
TOOLKIT_SKILLS = ("change-loop", "value-review", "project-bootstrap")
# a shell command that sends something out for review: codex directly, the shared runner, or an old per-project copy
REVIEW_RUN = ("codex exec", "codex_review.py", "run_review.py", "run_adversary.py")
# capability reminders (change-loop capabilities.md). Literal matches, counts only: a reminder is the fixed prefix at the
# start of a line; a human switching a capability on is a start command or the opening words of a drafted prompt;
# the "anything else to do / just waiting?" questions are a few whole phrasings, short turns only.
SUGGEST = re.compile(r"(?m)^[ \t]*建议启用：")      # not inside a markdown quote; fenced examples are stripped first
FENCE = re.compile(r"```.*?```", re.S)
CAP_CMD = re.compile(r"<command-name>/(loop|goal|batch|code-review)</command-name>(?:\s*<command-message>.*?</command-message>)?"
                     r"(?:\s*<command-args>\s*(?P<args>[^<]*)</command-args>)?", re.S)
CAP_OFF = re.compile(r"^(clear|stop|off|reset|none|cancel)\b", re.I)
CAP_START = re.compile(r"^(ultracode\s*[:：]|用\s*workflow\s*做这件事|use a workflow to\b|run a workflow\b|组一个团队做\s*[:：]"
                       r"|这次用同族评审顶上\s*[:：])", re.I)
PULL = re.compile(r"(还有什么|还有啥).{0,8}(做|干)|只剩等|就等.{0,24}(完成|结束|做完|跑完|出结果)|没有?(其他|别的).{0,8}(做|干|活|事)")
ASKS = re.compile(r"[？?]\s*$|[吗嘛吧呢]\s*[。.！!]?\s*$")   # the turn has to be a question
BIG_CARD = 40 * 1024          # v7.0 red line for one change file
STEP_CARDS_SIGNAL = 10        # 2 x the default big-investment threshold (5 changes)
TS = re.compile(r'"timestamp":"(\d{4}-\d{2}-\d{2})')


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *args], capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout


def bucket(path, product):
    f = path.replace("\\", "/")
    if f == "backlog.md": return "backlog"
    if f in ("CLAUDE.md", "AGENTS.md"): return "rules"
    if "/changes/" in f: return "change-files"
    if f.endswith("decisions.md"): return "decisions"
    if "watchlist" in f: return "watchlist"
    if "/retros/" in f: return "retros"
    if "/specs/" in f and f.endswith("spec.md"): return "spec"
    if f.startswith("tests/") or "/tests/" in f: return "tests"
    if f.startswith(product): return "product"
    return "other"


def median(xs):
    return statistics.median(xs) if xs else 0


def p90(sorted_xs):
    return sorted_xs[max(0, math.ceil(len(sorted_xs) * 0.9) - 1)] if sorted_xs else 0


def first_dir(repo, *candidates):
    for c in candidates:
        if os.path.isdir(os.path.join(repo, c)):
            return c
    return None


def git_readout(repo, since, until, product):
    raw = git(repo, "log", f"--since={since} 00:00:00", f"--until={until} 23:59:59", "--format=%x01%H", "--name-only")
    total = only_process = touch_product = touch_tests = 0
    for block in raw.split("\x01")[1:]:
        files = [l for l in block.split("\n")[1:] if l.strip()]
        kinds = {bucket(f, product) for f in files}
        total += 1
        if kinds and kinds <= PROCESS: only_process += 1
        if "product" in kinds: touch_product += 1
        if "tests" in kinds: touch_tests += 1
    out = {"commits": total, "commits_only_process": only_process, "commits_touch_product": touch_product,
           "commits_touch_tests": touch_tests,
           "deliver_commits": len(git(repo, "log", f"--since={since} 00:00:00", f"--until={until} 23:59:59",
                                      "--format=%h", "--grep=^deliver:").split()),
           # one "Reviewed:" line per review round, written in commit bodies from v7.1 on
           "review_records": len(re.findall(r"^Reviewed:", git(repo, "log", f"--since={since} 00:00:00",
                                            f"--until={until} 23:59:59", "--format=%b", "--grep=^Reviewed:"), re.M))}
    start = git(repo, "rev-list", "-1", f"--before={since} 00:00:00", "HEAD").strip()
    end = git(repo, "rev-list", "-1", f"--before={until} 23:59:59", "HEAD").strip()
    for name in ("CLAUDE.md", "AGENTS.md", "backlog.md"):
        key = name.split(".")[0].lower()
        # a file born inside the window is measured from its first commit
        born = git(repo, "log", "--reverse", f"--since={since} 00:00:00", "--format=%H", "--", name).split()
        for tag, rev in (("start", start), ("end", end)):
            size = git(repo, "cat-file", "-s", f"{rev}:{name}").strip() if rev else ""
            if tag == "start" and not size.isdigit() and born:
                size = git(repo, "cat-file", "-s", f"{born[0]}:{name}").strip()
            out[f"{key}_bytes_{tag}"] = int(size) if size.isdigit() else None
    return out


def cards_readout(repo, changes_rel, since, until):
    out = {"cards": 0}
    if not changes_rel:
        return out
    base = os.path.join(repo, changes_rel)
    out["cards_in_flight"] = len(glob.glob(os.path.join(base, "*", "change.md"))) - \
        (1 if os.path.isfile(os.path.join(base, "archive", "change.md")) else 0)
    arch = os.path.join(base, "archive")
    sizes = []; days = set(); labels = collections.Counter()
    waived = checked = no_contract = no_route = withdrawn = weak_waiver = many_failures = 0
    for name in sorted(os.listdir(arch)) if os.path.isdir(arch) else []:
        day = name[:10]
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) or not since <= day <= until:
            continue
        path = os.path.join(arch, name, "change.md")
        if not os.path.isfile(path):
            path = os.path.join(arch, name)
            if not (os.path.isfile(path) and path.endswith(".md")):
                continue
        text = open(path, encoding="utf-8", errors="replace").read()
        sizes.append(len(text.encode("utf-8"))); days.add(day)
        if not re.search(r"^Route:", text, re.M): no_route += 1
        if "## Loop Contract" not in text: no_contract += 1
        m = re.search(r"^主线: (.*)$", text, re.M)
        labels[re.sub(r"[（(].*", "", m.group(1))[:9] if m else "?"] += 1
        gate = re.search(r"^- Gate: (.*)$", text, re.M)
        gate = gate.group(1) if gate else ""
        if gate.startswith(("免", "**免", "无")):
            waived += 1
            if re.search(r"简单|明显|很小|太小|改动小|小改", gate): weak_waiver += 1
        checks = re.search(r"^- Checks: (.*)$", text, re.M)
        if checks and not checks.group(1).strip().startswith(("无", "<")): checked += 1
        if re.search(r"出口态?\s*[:：]\s*\**\s*WITHDRAWN|^#+ *WITHDRAWN", text, re.M): withdrawn += 1
        notes = re.search(r"^## 注记\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        if notes and len(re.findall(r"tried", notes.group(1), re.I)) >= 3: many_failures += 1
    sizes.sort()
    per_step = sorted(labels.values(), reverse=True)
    out.update({
        "cards": len(sizes), "card_active_days": len(days),
        "cards_per_active_day": round(len(sizes) / len(days), 1) if days else 0,
        "card_bytes_median": int(median(sizes)), "card_bytes_p90": p90(sizes),
        "card_bytes_total": sum(sizes), "cards_over_40kb": sum(s > BIG_CARD for s in sizes),
        "mainline_steps": len(labels), "cards_per_step_top5": per_step[:5],
        "cards_per_step_median": median(per_step), "steps_with_10plus_cards": sum(c >= STEP_CARDS_SIGNAL for c in per_step),
        "cards_gate_waived": waived, "cards_with_checks_line": checked,
        "cards_without_loop_contract": no_contract, "cards_without_route_line": no_route,
        "cards_withdrawn": withdrawn, "gate_waivers_with_weak_reason": weak_waiver,
        "cards_with_3plus_failure_notes": many_failures,
    })
    return out


def specs_readout(repo, specs_rel):
    files = glob.glob(os.path.join(repo, specs_rel, "*", "spec.md")) if specs_rel else []
    scenarios = 0
    for f in files:
        scenarios += len(re.findall(r"^#### Scenario", open(f, encoding="utf-8", errors="replace").read(), re.M))
    return {"spec_files": len(files), "spec_kb": sum(os.path.getsize(f) for f in files) // 1024, "spec_scenarios": scenarios}


def human_text(j):
    """Text of a turn typed by the human, or None."""
    if j.get("isSidechain") or j.get("isMeta") or j.get("isCompactSummary"):
        return None
    c = (j.get("message") or {}).get("content")
    if isinstance(c, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
            return None
        c = " ".join(str(b.get("text", "")) for b in c if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(c, str):
        return None
    c = c.strip()
    return c if c and not c.startswith(("<", "[")) else None


def parse_ts(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def logs_readout(logs, since, until, phrases):
    files = sorted(glob.glob(os.path.join(logs, "*.jsonl"))) if logs and os.path.isdir(logs) else []
    sessions = compactions = sessions_compacted = size_checks = hook_fired = hook_errors = review_runs = agent_calls = polls = 0
    peaks = []; per_day = collections.Counter(); idle_all = []; skills = collections.Counter()
    cont_total = cont_opening = cont_away = 0; cont_mid = []; phrase_hits = collections.Counter()
    pulls = suggestions = cap_cmds = 0
    for path in files:
        peak = 0; compact_here = 0; last_assistant = None; seen = False
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if len(line) > 3_000_000:
                    continue
                is_user = '"type":"user"' in line; is_assistant = '"type":"assistant"' in line
                m = TS.search(line)
                in_window = not m or since <= m.group(1) <= until
                if in_window:
                    if '"subtype":"compact_boundary"' in line:
                        compact_here += 1
                    if "warn-backlog-size" in line and '"type":"attachment"' in line:
                        if "hook_blocking_error" in line: hook_fired += 1          # the 8 KB reminder itself
                        elif "hook_non_blocking_error" in line: hook_errors += 1   # the hook failed to run
                if not (is_user or is_assistant):
                    continue
                try:
                    j = json.loads(line)
                except ValueError:
                    continue
                if j.get("isSidechain"):
                    continue
                t = parse_ts(j.get("timestamp") or "")
                msg = j.get("message") or {}
                if j.get("type") == "assistant":
                    if t: last_assistant = t
                    if not in_window:
                        continue
                    seen = True
                    u = msg.get("usage") or {}
                    peak = max(peak, (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
                               + (u.get("cache_creation_input_tokens") or 0))
                    for b in msg.get("content") if isinstance(msg.get("content"), list) else []:
                        if isinstance(b, dict) and b.get("type") == "text" and SUGGEST.search(FENCE.sub("", str(b.get("text", "")))):
                            suggestions += 1
                        if not isinstance(b, dict) or b.get("type") != "tool_use":
                            continue
                        name = b.get("name"); inp = b.get("input") or {}
                        if name in ("Agent", "Task"): agent_calls += 1
                        elif name == "Skill" and str(inp.get("skill")) in TOOLKIT_SKILLS: skills[str(inp.get("skill"))] += 1
                        elif name in ("Bash", "PowerShell"):
                            cmd = str(inp.get("command", ""))
                            if any(k in cmd for k in REVIEW_RUN): review_runs += 1
                            if "wc -c" in cmd and "backlog.md" in cmd: size_checks += 1
                    continue
                text = human_text(j)
                if in_window and not j.get("isMeta"):
                    raw = msg.get("content")
                    if isinstance(raw, list):
                        raw = " ".join(str(b.get("text", "")) for b in raw if isinstance(b, dict) and b.get("type") == "text")
                    m_cmd = CAP_CMD.search(raw) if isinstance(raw, str) else None
                    if (m_cmd and not CAP_OFF.match((m_cmd.group("args") or "").strip())) or (text and CAP_START.match(text)):
                        cap_cmds += 1
                if text is None or not in_window:
                    continue
                if len(text) <= 80 and PULL.search(text) and ASKS.search(text): pulls += 1
                per_day[(j.get("timestamp") or "")[:10]] += 1
                gap = (t - last_assistant).total_seconds() / 60 if t and last_assistant else None
                if gap is not None: idle_all.append(gap)
                for p in phrases:
                    if p in text: phrase_hits[p] += 1
                if "进度" in text and len(text) <= 12: polls += 1
                if text in CONTINUE:
                    cont_total += 1
                    if gap is None: cont_opening += 1
                    elif gap > 240: cont_away += 1
                    else: cont_mid.append(gap)
        if seen:
            sessions += 1; peaks.append(peak)
            compactions += compact_here; sessions_compacted += bool(compact_here)
    peaks.sort()
    weeks = max(1.0, ((date.fromisoformat(until) - date.fromisoformat(max(since, min(per_day) if per_day else since))).days + 1) / 7)
    def per_week(n):
        return round(n / weeks, 1)
    return {
        "waiting_pulls": pulls, "waiting_pulls_per_week": per_week(pulls),
        "capability_suggestions": suggestions, "capability_commands": cap_cmds,
        "log_weeks": round(weeks, 1),
        "bare_continue_mid_per_week": per_week(len(cont_mid)), "bare_continue_opening_per_week": per_week(cont_opening),
        "progress_polls_per_week": per_week(polls), "backlog_size_checks_per_week": per_week(size_checks),
        "backlog_hook_fired_per_week": per_week(hook_fired),
        "log_files": len(files), "sessions": sessions, "compactions": compactions, "sessions_compacted": sessions_compacted,
        "context_peak_median": int(median(peaks)), "context_peak_p90": p90(peaks),
        "human_turn_days": len(per_day), "human_turns": sum(per_day.values()),
        "human_turns_per_day_median": median(list(per_day.values())), "idle_before_human_turn_min_median": round(median(idle_all), 1),
        "bare_continue": cont_total, "bare_continue_session_opening": cont_opening, "bare_continue_after_4h": cont_away,
        "bare_continue_mid_session": len(cont_mid), "bare_continue_mid_idle_min_median": round(median(cont_mid), 1),
        "bare_continue_mid_idle_hours": round(sum(cont_mid) / 60, 1),
        "progress_polls": polls, "backlog_size_checks": size_checks, "backlog_hook_fired": hook_fired,
        "backlog_hook_errors": hook_errors,
        "review_runs": review_runs, "review_runs_per_week": per_week(review_runs), "agent_calls": agent_calls,
        "skill_calls": dict(skills), "phrase_turns": dict(phrase_hits),
    }


def pct(a, b):
    return f"{a * 100 / b:.1f}%" if b else "-"


# key, label, direction (down / zero / info)
TRACKED = [
    ("share_only_process", "只动流程文件的提交占比", "down"),
    ("cards_per_step_median", "每个主线步的卡数（中位）", "down"),
    ("cards_per_step_top5", "卡最多的几个主线步", "down"),
    ("card_bytes_median", "卡的中位大小（字节）", "down"),
    ("review_runs_per_week", "每周送审次数（codex exec 或评审运行器的调用）", "down"),
    ("review_records", "提交里的评审记录（Reviewed: 行）", "info"),
    ("bare_continue_mid_per_week", "每周会话中途光写「继续」", "down"),
    ("backlog_size_checks_per_week", "每周查 backlog 大小的次数", "zero"),
    ("backlog_hook_fired_per_week", "每周 backlog 提醒 hook 触发次数", "zero"),
    ("cards_over_40kb", "超过 40 KB 的卡", "zero"),
    ("rules_bytes_end", "规则文件字节", "info"),
    ("backlog_bytes_end", "backlog 字节", "info"),
    ("context_peak_median", "会话上下文峰值（中位）", "info"),
    ("progress_polls_per_week", "每周问进度次数", "info"),
    ("bare_continue_opening_per_week", "每周新会话开场的「继续」", "info"),
    ("waiting_pulls_per_week", "每周匹配到的等待追问（「还有什么可做 / 就只剩等」）", "down"),
    ("capability_suggestions", "能力启用建议（行首的「建议启用：」）", "info"),
    ("capability_commands", "人发出的能力命令", "info"),
]
WORD = {"down": "该降", "zero": "该归零", "info": "只记"}


def report(r):
    g = r
    rules_s = g.get("claude_bytes_start") or g.get("agents_bytes_start"); rules_e = g.get("claude_bytes_end") or g.get("agents_bytes_end")
    print(f"== {r['project']}  提交 {r['since']}..{r['until']}  日志 {r['log_since']}..{r['until']}")
    print("-- 提交")
    print(f"提交总数 {g['commits']}｜只动流程文件 {g['commits_only_process']}（{pct(g['commits_only_process'], g['commits'])}）"
          f"｜动到产品代码 {g['commits_touch_product']}（{pct(g['commits_touch_product'], g['commits'])}）"
          f"｜动到测试 {g['commits_touch_tests']}｜deliver: 提交 {g['deliver_commits']}｜评审记录（Reviewed: 行）{g['review_records']}")
    print(f"规则文件 {rules_s} → {rules_e} 字节｜backlog.md {g.get('backlog_bytes_start')} → {g.get('backlog_bytes_end')} 字节")
    print("-- 卡（归档的 change 文件）")
    if g["cards"]:
        print(f"归档 {g['cards']} 张，{g['card_active_days']} 个活跃日，每活跃日 {g['cards_per_active_day']} 张｜在途 {g.get('cards_in_flight', 0)} 张")
        print(f"大小：中位 {g['card_bytes_median']}，p90 {g['card_bytes_p90']}，合计 {g['card_bytes_total']} 字节｜超过 40 KB：{g['cards_over_40kb']} 张")
        print(f"主线步 {g['mainline_steps']} 个｜每步卡数：中位 {g['cards_per_step_median']}，最多的 {g['cards_per_step_top5']}｜卡数 ≥{STEP_CARDS_SIGNAL} 的步：{g['steps_with_10plus_cards']} 个")
        print(f"写明免评审（Gate 行）{g['cards_gate_waived']}（{pct(g['cards_gate_waived'], g['cards'])}）｜写了触发的检查（Checks 行）{g['cards_with_checks_line']}")
        print(f"缺 Loop Contract {g['cards_without_loop_contract']}｜缺 Route 行 {g['cards_without_route_line']}｜WITHDRAWN {g['cards_withdrawn']}"
              f"｜免评审理由含「简单 / 明显 / 小」{g['gate_waivers_with_weak_reason']}｜失败注记 ≥3 条的卡 {g['cards_with_3plus_failure_notes']}")
    else:
        print("窗口内没有归档的 change 文件")
    print(f"主 spec {g['spec_files']} 个，合计 {g['spec_kb']} KB，场景 {g['spec_scenarios']} 个")
    print("-- 会话日志（只有 Claude Code；只计数）")
    if not g["log_files"]:
        print("没有找到会话日志")
        return
    print(f"日志覆盖 {g['log_weeks']} 周（对照基线时看每周的数）")
    print(f"会话 {g['sessions']} 个｜压缩 {g['compactions']} 次，发生在 {g['sessions_compacted']} 个会话里"
          f"｜上下文峰值：中位 {g['context_peak_median']:,}，p90 {g['context_peak_p90']:,} token")
    print(f"人的发言 {g['human_turns']} 次，{g['human_turn_days']} 天，每天中位 {g['human_turns_per_day_median']} 次"
          f"｜AI 停下到人回应：中位 {g['idle_before_human_turn_min_median']} 分钟")
    print(f"光写「继续」{g['bare_continue']} 次：新会话开场 {g['bare_continue_session_opening']}，离开 4 小时以上回来 {g['bare_continue_after_4h']}，"
          f"会话中途 {g['bare_continue_mid_session']}（之前空等中位 {g['bare_continue_mid_idle_min_median']} 分钟，合计 {g['bare_continue_mid_idle_hours']} 小时）")
    print(f"问进度 {g['progress_polls']} 次｜查 backlog 大小 {g['backlog_size_checks']} 次｜backlog 提醒 hook 触发 {g['backlog_hook_fired']} 次，报错 {g['backlog_hook_errors']} 次")
    print(f"送审（codex exec 或评审运行器的调用）{g['review_runs']} 次（每周 {g['review_runs_per_week']}）｜子代理派发 {g['agent_calls']} 次｜skill 调用 {g['skill_calls']}")
    print(f"匹配到的等待追问（还有什么可做 / 就只剩等）{g['waiting_pulls']} 次｜能力启用建议 {g['capability_suggestions']} 次"
          f"｜人发出的能力命令 {g['capability_commands']} 次")
    if g["phrase_turns"]:
        print(f"含指定短语的人的发言：{g['phrase_turns']}")


def compare(old, new):
    print(f"-- 对照基线（{old.get('since')}..{old.get('until')} → {new['since']}..{new['until']}）")
    for key, label, direction in TRACKED:
        a, b = old.get(key), new.get(key)
        note = ""
        if direction == "zero" and b: note = "  ← 应为 0"
        if key == "backlog_bytes_end" and a and b and b >= 2 * a: note = "  ← 比基线翻倍"
        print(f"{label}：{a} → {b}（{WORD[direction]}）{note}")


def main():
    ap = argparse.ArgumentParser(description="Workflow cost readout: counts only.")
    ap.add_argument("repo")
    ap.add_argument("--since"); ap.add_argument("--until"); ap.add_argument("--log-since")
    ap.add_argument("--logs"); ap.add_argument("--product", default=DEFAULT_PRODUCT)
    ap.add_argument("--phrase", action="append", default=[])
    ap.add_argument("--json"); ap.add_argument("--baseline")
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    until = a.until or date.today().isoformat()
    since = a.since or (date.fromisoformat(until) - timedelta(days=28)).isoformat()
    log_since = a.log_since or since
    logs = a.logs or os.path.join(os.path.expanduser("~"), ".claude", "projects", re.sub(r"[^A-Za-z0-9]", "-", repo))
    product = tuple(p for p in a.product.split(",") if p)
    r = {"project": os.path.basename(repo), "since": since, "until": until, "log_since": log_since}
    r.update(git_readout(repo, since, until, product))
    r.update(cards_readout(repo, first_dir(repo, "docs/changes", "openspec/changes"), since, until))
    r.update(specs_readout(repo, first_dir(repo, "docs/specs", "openspec/specs")))
    r.update(logs_readout(logs, log_since, until, a.phrase))
    r["share_only_process"] = pct(r["commits_only_process"], r["commits"])
    r["rules_bytes_end"] = r.get("claude_bytes_end") or r.get("agents_bytes_end")
    report(r)
    if a.baseline:
        compare(json.load(open(a.baseline, encoding="utf-8")), r)
    if a.json:
        json.dump(r, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
