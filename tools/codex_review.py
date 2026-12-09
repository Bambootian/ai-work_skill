"""Shared read-only Codex runner for reviews and direction adversaries.

usage:
  python -X utf8 -I -B codex_review.py <prompt.txt> <workdir> <outdir>
         [--model M] [--effort xhigh] [--timeout 3300] [--stall 900] [--stop-at 90]
         [--online] [--codex PATH] [--dry-run]

The prompt goes in on stdin; Codex runs in <workdir> with a read-only sandbox.
<outdir> receives last_message.txt, events.jsonl, stderr.txt and run_log.json.
Run one session at a time: parallel sessions sharing an MCP server have exhausted
the memory of a 16 GB machine.

What it takes care of:
- weekly quota is read from the newest Codex session logs before the run; at or
  above --stop-at percent it stops with exit 3 so the user can decide;
- offline by default, with the whole switch group (web_search="disabled" alone
  does not disable search on 0.170); --online keeps the user's configuration;
- `codex` is resolved with shutil.which (on Windows it is a .cmd shell);
- on timeout the whole process tree is killed, not only the .cmd shell;
- a run that produces no event after turn.started for --stall seconds is killed
  and retried once; every other failure stops.

exit: 0 turn completed | 2 failed | 3 quota stop line | 4 timed out or stalled twice
"""
import argparse
import glob
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time

OFFLINE = ["--ignore-user-config", "-c", 'web_search="disabled"', "-c", "features.apps=false",
           "-c", "sandbox_workspace_write.network_access=false",
           "-c", "memories.generate_memories=false", "-c", "memories.use_memories=false"]
WEEK_MINUTES = 7 * 24 * 60


def quota():
    """(used_percent, window_minutes) of the weekly limit from the newest session log that has one."""
    files = glob.glob(os.path.join(os.path.expanduser("~"), ".codex", "sessions", "**", "rollout-*.jsonl"), recursive=True)
    for fp in sorted(files, key=os.path.getmtime, reverse=True)[:3]:
        last = None
        with open(fp, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if "rate_limits" not in line:
                    continue
                try:
                    j = json.loads(line)
                except ValueError:
                    continue
                rl = (j.get("payload") or {}).get("rate_limits") or j.get("rate_limits") or {}
                windows = [w for w in (rl.get("primary"), rl.get("secondary")) if w and w.get("used_percent") is not None]
                weekly = [w for w in windows if (w.get("window_minutes") or 0) >= WEEK_MINUTES] or windows
                if weekly:
                    w = max(weekly, key=lambda x: x["used_percent"])
                    last = (w["used_percent"], w.get("window_minutes"))
        if last:
            return last
    return None


def configured(key):
    """A top-level string value from ~/.codex/config.toml (--ignore-user-config drops it)."""
    try:
        text = open(os.path.join(os.path.expanduser("~"), ".codex", "config.toml"), encoding="utf-8").read()
    except OSError:
        return None
    m = re.search(rf'^{key}\s*=\s*"([^"]+)"', text.split("\n[")[0], re.M)
    return m.group(1) if m else None


def kill_tree(proc):
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    proc.wait()


def event_lines(path):
    try:
        with open(path, "rb") as fh:
            return sum(1 for line in fh if line.strip())
    except OSError:
        return 0


def attempt(cmd, prompt_file, workdir, outdir, timeout, stall):
    events = os.path.join(outdir, "events.jsonl")
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    t0 = time.time()
    with open(prompt_file, "rb") as pf, open(events, "wb") as ev, open(os.path.join(outdir, "stderr.txt"), "wb") as er:
        proc = subprocess.Popen(cmd, stdin=pf, stdout=ev, stderr=er, cwd=workdir, **group)
        outcome = "exited"
        while proc.poll() is None:
            time.sleep(1)
            elapsed = time.time() - t0
            if elapsed > timeout:
                outcome = "timeout"
            elif elapsed > stall and event_lines(events) <= 2:
                outcome = "stalled"      # only thread.started / turn.started: the upstream hang
            if outcome != "exited":
                kill_tree(proc)
                break
    return outcome, proc.returncode, round(time.time() - t0, 1)


def main():
    ap = argparse.ArgumentParser(description="Read-only Codex review / adversary runner.")
    ap.add_argument("prompt"); ap.add_argument("workdir"); ap.add_argument("outdir")
    ap.add_argument("--model"); ap.add_argument("--effort", default="xhigh")
    ap.add_argument("--timeout", type=int, default=3300); ap.add_argument("--stall", type=int, default=900)
    ap.add_argument("--stop-at", type=float, default=90.0)
    ap.add_argument("--online", action="store_true"); ap.add_argument("--codex"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    codex = a.codex or shutil.which("codex.cmd") or shutil.which("codex")
    if not codex:
        print("codex not found on PATH: tell the user, do not fall back to another reviewer silently")
        return 2
    model = a.model or configured("model")
    if not model and not a.online:
        print("no --model given and none in ~/.codex/config.toml (the offline switches ignore the user configuration)")
        return 2
    cmd = [codex, "exec", "-s", "read-only", "--skip-git-repo-check", "--json",
           "-c", f'model_reasoning_effort="{a.effort}"', "-o", os.path.join(a.outdir, "last_message.txt")]
    if model:
        cmd += ["-m", model]
    if not a.online:
        cmd += OFFLINE
        if os.name == "nt":
            cmd += ["-c", 'windows.sandbox="elevated"']   # without it a read-only session can read nothing

    q0 = quota()
    print("weekly quota before:", q0, flush=True)
    if a.dry_run:
        print(" ".join(cmd))
        return 0
    if q0 and q0[0] >= a.stop_at:
        print(f"weekly quota at or above {a.stop_at:g}%: stop and ask the user")
        return 3

    attempts = []
    for _ in range(2):
        outcome, code, elapsed = attempt(cmd, a.prompt, a.workdir, a.outdir, a.timeout, a.stall)
        attempts.append({"outcome": outcome, "exit": code, "elapsed_s": elapsed})
        if outcome != "stalled":
            break
    text = open(os.path.join(a.outdir, "events.jsonl"), encoding="utf-8", errors="replace").read()
    log = {"attempts": attempts, "quota_before": q0, "quota_after": quota(), "model": model, "offline": not a.online,
           "turn_completed": '"turn.completed"' in text, "turn_failed": '"turn.failed"' in text,
           "search_events": text.count("web_search") + text.count("web_run"), "prompt_bytes": os.path.getsize(a.prompt)}
    json.dump(log, open(os.path.join(a.outdir, "run_log.json"), "w", encoding="utf-8"), indent=1)
    print(log)
    if attempts[-1]["outcome"] != "exited":
        return 4
    return 0 if log["turn_completed"] and not log["turn_failed"] else 2


if __name__ == "__main__":
    sys.exit(main())
