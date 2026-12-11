"""Synthetic cases for the three capability counters in tools/readout.py (waiting pulls, suggestions, commands)."""
import importlib.util
import io
import json
import os
import sys
import tempfile

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("readout", os.path.join(root, "tools", "readout.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
out = sys.stdout


def turn(kind, text, ts="2026-12-10T00:00:00Z"):
    if kind == "assistant":
        return {"type": "assistant", "timestamp": ts,
                "message": {"content": [{"type": "text", "text": text}], "usage": {"input_tokens": 1}}}
    return {"type": "user", "timestamp": ts, "message": {"content": text}}


def cmd(name, args):
    return ("<command-name>/%s</command-name>\n            <command-message>%s</command-message>\n"
            "            <command-args>%s</command-args>" % (name, name, args))


# name -> (turns, (waiting_pulls, suggestions, commands))
cases = {
    "prefix discussed mid-line, workflow refused, unrelated 'what else'":
        ([turn("assistant", "规则里的前缀是「建议启用：」"), turn("user", "不要用 workflow。还有什么依赖？")], (0, 0, 0)),
    "real reminder at line start":
        ([turn("assistant", "做完了。\n\n建议启用：定时现查。\n原因：…")], (0, 1, 0)),
    "reminder quoted back (markdown quote) is not a reminder":
        ([turn("assistant", "> 建议启用：A")], (0, 0, 0)),
    "reminder inside a fenced example is not a reminder":
        ([turn("assistant", "格式是这样：\n```\n建议启用：<能力名>。\n```\n")], (0, 0, 0)),
    "workflow mentioned to refuse it":
        ([turn("user", "用 workflow 的方案先别启动。")], (0, 0, 0)),
    "asking to reword a status string":
        ([turn("user", "把“只剩等”改成“运行中”。")], (0, 0, 0)),
    "/loop typed":
        ([turn("user", cmd("loop", "30m 查云机"))], (0, 0, 1)),
    "/goal clear is not a start":
        ([turn("user", cmd("goal", "clear"))], (0, 0, 0)),
    "/goal with a condition":
        ([turn("user", cmd("goal", "all tests pass"))], (0, 0, 1)),
    "/model is not a capability":
        ([turn("user", cmd("model", ""))], (0, 0, 0)),
    "drafted team prompt sent":
        ([turn("user", "组一个团队做：迁移报表。队友：…")], (0, 0, 1)),
    "drafted same-family prompt sent":
        ([turn("user", "这次用同族评审顶上：范围 pipeline/ …")], (0, 0, 1)),
    "ultracode prompt":
        ([turn("user", "ultracode: 这个测试修不动")], (0, 0, 1)),
    "plain-words workflow":
        ([turn("user", "用 workflow 做这件事：逐模块迁移")], (0, 0, 1)),
    "waiting pull: only waiting left":
        ([turn("user", "那现在我需要做的就只剩等云机上的第一段任务完成？")], (1, 0, 0)),
    "waiting pull: anything else to do":
        ([turn("user", "现在还有什么活可以干嘛？")], (1, 0, 0)),
    "waiting pull: nothing else that must be done":
        ([turn("user", "在云机上的第一段做完前，就暂时没其他必须要做的活了吧？")], (1, 0, 0)),
    "not a pull: waiting for your go-ahead":
        ([turn("user", "就等你点头了是吗，那我点头")], (0, 0, 0)),
}
ok = True
for name, (turns, want) in cases.items():
    d = tempfile.mkdtemp()
    with io.open(os.path.join(d, "a.jsonl"), "w", encoding="utf-8") as f:
        for t in turns:
            f.write(json.dumps(t, ensure_ascii=False, separators=(",", ":")) + "\n")
    g = r.logs_readout(d, "2026-12-01", "2026-12-31", [])
    got = (g["waiting_pulls"], g["capability_suggestions"], g["capability_commands"])
    ok &= got == want
    out.write(("PASS " if got == want else "FAIL ") + str(got) + " want " + str(want) + "  " + name + "\n")
out.write("ALL PASS\n" if ok else "SOME FAILED\n")
