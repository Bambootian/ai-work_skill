# tools

两个脚本，留在工具包 clone 里，不复制到项目。skill 通过 `~/.claude/my-work-skill.toolkit-path` 找到这里。

## readout.py：成本读数

读一个项目的 git 历史、归档的 change 文件、常驻文件和 Claude Code 会话日志，**只输出计数，不输出内容**。
里程碑汇总的「成本读数」段和工具包发版前后的对照都用它；它取代 `FIELD-LOG.md` 里靠事后回填的文字观察位。

```
python -I -B tools/readout.py <项目根> [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--log-since YYYY-MM-DD]
       [--logs <会话日志目录>] [--product <前缀,前缀>] [--phrase <短语>]... [--json <存读数>] [--baseline <上次的 json>]
```

- 默认看最近 28 天；会话日志目录按项目路径从 `~/.claude/projects/` 推出。
- `--json` 存下这次的数，`--baseline` 把上次的数并排打出来，并标出该降的、该归零的、只记不评的。
- `--phrase` 数人的发言里出现某个短语的次数（只给次数）。
- `--product` 是算「动到产品代码的提交」用的路径前缀，默认 `pipeline/,src/,scripts/,cli.py,skills/`，别的工程要自己给。

送审次数有两个数：命令里出现 `codex exec`、`codex_review.py` 或旧的逐项目评审脚本（`run_review.py` / `run_adversary.py`）
的调用次数；以及提交正文里 `Reviewed:` 行的条数（v7.1 起每轮评审记一行，不依赖用哪个工具送审）。

局限：
- 只有 Claude Code 的日志，而且 **Claude Code 默认删掉 30 天前的会话日志**：基线要在量的当时用 `--json` 存下来，以后对照
  看每周的数（`--baseline` 打的就是每周的数），窗口不要超过 30 天。
- 子代理的 token 没有计入；「继续」「问进度」按字面匹配短发言，换了说法的会漏。
- 能力表的三个数（v7.3），都是字面匹配、只报数：等待追问按几种完整句式匹配 80 字以内的发言（「还有什么……做 / 干」「只剩等」
  「就等……完成」「没其他……要做」）；建议次数数的是 AI 文字里**行首**的 `建议启用：`；人发出的能力命令数的是 `/loop`、`/goal`、
  `/batch`、`/code-review`（`/goal clear` 这类关掉的不算）和以 `ultracode`、「用 workflow」「组一个团队做」「这次用同族评审顶上」
  开头的发言——人把代拟的提示词改了开头就数不到。不做「这条命令之前有没有被提醒过」的归因：试过按 24 小时配对，无关的
  建议会被算成提醒过，删了；漏提靠里程碑汇总的回头看。定时任务每次唤醒算不算一条命令没验过。
- 「每个主线步的卡数」按 change 文件 `主线:` 行的前几个字归并，同一步写法不一会被拆开。

底本是 `docs/evidence/2026-12-09-v8-audit/scripts/` 里的一次性取证脚本。没有搬过来的：决定编号被哪些文件引用、
change 文件各段的字节占比、各工具调用次数、逐条分类的回测——那些是一次性的发现，不是要跟踪的数。

## codex_review.py：共用的 Codex 只读评审与反方运行器

```
python -X utf8 -I -B tools/codex_review.py <提示词文件> <工作目录> <输出目录>
       [--model M] [--effort xhigh] [--timeout 3300] [--stall 900] [--stop-at 95] [--online] [--codex <路径>] [--dry-run]
```

提示词从 stdin 喂，Codex 在工作目录里以只读沙箱跑；输出目录里是 `last_message.txt`、`events.jsonl`、`stderr.txt`、
`run_log.json`。方向反方把工作目录指到快照目录即可。**同时只跑一个。**

它替你处理的：
- 开跑前从最新的 Codex 会话日志读周额度，到 `--stop-at`（默认 95%，用户 2026-12-09 从 90% 提上来）就停下并以 3 退出，由人定。
- 默认断网，用的是整组开关（0.170 起单独 `web_search="disabled"` 关不掉搜索）；`--online` 保留用户配置。
  断网时不读用户配置，模型从 `~/.codex/config.toml` 的 `model` 取，或用 `--model` 给。
- `codex` 在 Windows 上是 `.cmd` 外壳：用 `shutil.which` 解析；超时杀的是整棵进程树。
- 发出请求后 `--stall` 秒内事件流没有任何新事件，按上游卡住处理：杀掉、重试一次。其余失败一律停下。

退出码：0 完成｜2 失败｜3 到额度停止线｜4 超时或连续两次卡住。

验证（2026-12-09）：用替身程序（经 `.cmd` 外壳启动）跑过额度停止、正常完成、卡住一次后重试成功、连续卡住、超时，
每次之后没有残留进程。同日对真的 Codex（codex-cli 0.170.0，Windows）跑了一次暗号探针：工作目录里放一个带暗号的文件，
让它读出暗号、报告有没有搜索工具、用 `curl.exe` 访问外站、试着写一个文件——暗号读对，没有搜索工具，`curl` 返回 000，
写文件被拦，事件流里 0 条搜索事件，31 秒完成。也就是只读沙箱读得到文件、整组断网开关有效。Codex 升级后要重新核。
