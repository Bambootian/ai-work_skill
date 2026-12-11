# Hooks（harness 层强制）

文本约束是软约束，PreToolUse / PostToolUse hook 是硬约束：零上下文成本，去留只看误报率
（GUIDE §1 原则 4）。部署由 project-bootstrap Step 3 执行；本目录是源码与用例的唯一权威。

## 原则

| 原则 | 说明 |
|---|---|
| 只堵错路，不堵正路 | hook 阻断 / 提醒错误行为；正确路径由文本引导 |
| 通用 | 脚本不含项目特定逻辑；heavy-test 模板的三个占位符是唯一例外 |
| 不造成死锁 | 硬 block 仅限「该项目里永远不合法」的行为；有合法例外的用软提醒 |
| 分层 | Tier 1 硬 block = exit 2 + stderr；Tier 2 软提醒 = exit 0 + JSON additionalContext，或 exit 2 + stderr |

**写法法则**（2026-09-08 / 09-11 实测 Claude Code 2.1.259 + Windows PowerShell 5.1，缘由见
project-bootstrap Step 3）：工具事件下模型看得见的只有 JSON `hookSpecificOutput.additionalContext`
或 exit 2 + stderr，`exit 0 + 纯文本 stdout` 只进 debug 日志；脚本只含 ASCII（检查用 python 读
字节，别用 `grep -P`）；stdin **和 stdout / stderr 都**显式设 UTF-8——只设 InputEncoding 时，
输出里引用的输入原文（如被拦的命令）按 cp936 编码，会话里显示为乱码；坏 JSON 显式 exit 1。
本目录脚本已全部按此写成。

## 清单

| 脚本 | 事件 / matcher | Tier | 行为 |
|---|---|---|---|
| `block-unsafe-test-commands-TEMPLATE.ps1` | PreToolUse / `Bash\|PowerShell` | 1 | 阻断裸跑测试命令（无 filter、无 escape var）；填空后去掉 `-TEMPLATE` |
| `warn-destructive-git.ps1` | PreToolUse / `Bash\|PowerShell` | 2 | `reset --hard` / `push -f` / `checkout .` / `restore .` / `clean -f` / `branch -D` 提醒 |
| `context-line.ps1`（**机器级**，v7.2） | PostToolUse / `Bash\|PowerShell` | 2 | 每次 `git commit` 之后读会话日志里主线最近一次回应的用量（输入 + 缓存读 + 缓存写），过线（默认 50 万 token）就提醒模型找安全停点、交接、停下（v7.3 起多一句：本会话不再启用能力；完整命中能力表某一行的，把写好的提示词放进收尾汇报和交接的「没敲定的」）；线以下和其他命令静默。v7.3 起同一个脚本也注册在 UserPromptSubmit：有话进来（人发话、定时唤醒、后台任务回报）时也量，过了线先告诉人、新活最好换会话 |

`warn-apply-phase`（v3）已在 v5 切除（FIELD-LOG 2026-08-14 ablation 台账）；`block-replaced-skills`、
`block-superpowers-specs-dir` 随 superpowers 插件退役于 v6.1，`warn-route-before-opsx` 随 OpenSpec 退役于 v7.0
（matcher 无对象；路由两行写在 change 文件头部）——FIELD-LOG 2026-10-15；这三类旧注册留着无害。
`warn-backlog-size` 随 backlog 的 8 KB 上限退役于 v7.1（FIELD-LOG 2026-12-09：两个项目四周多里为守这条线查了 464 次
大小、提醒触发 435 次）——**这一个的旧注册要注销并删掉项目里的脚本副本**：留着它会继续按 8 KB 提醒。

## 注册（`.claude/settings.json`，MERGE 不覆盖）

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash|PowerShell", "hooks": [
        { "type": "command", "command": "powershell -NoProfile -File \"$CLAUDE_PROJECT_DIR/.claude/scripts/warn-destructive-git.ps1\"" },
        { "type": "command", "command": "powershell -NoProfile -File \"$CLAUDE_PROJECT_DIR/.claude/scripts/block-unsafe-test-commands.ps1\"" } ] }
    ]
  }
}
```

命令类 matcher 必须写 `Bash|PowerShell`（2026-08-09 zd-tool 实测：Windows 会话主 shell 是
PowerShell，只写 `Bash` 根本不触发，hook 静默失效）。

脚本路径必须走 `$CLAUDE_PROJECT_DIR`，**不能写相对路径**（2026-09-23 new-review-create 实测）。
hook 的工作目录**跟着工具当前的 cwd 走**，不是项目根：会话里一旦 `cd` 进子目录，
`.claude/scripts/x.ps1` 就解析到 `<子目录>/.claude/scripts/`，PowerShell 报
`The argument '...' to the -File parameter does not exist`。它是 non-blocking 的，所以表现为刷屏噪音——
**真实后果是守卫在子目录里静默失效**：destructive-git 拦不住，而这恰恰是干活最深、
最需要守卫的时候。探针实测 `cwd=/e/proj/runs/n2-01 dir=[E:/opc_project/new-review-create]`：
变量由 Claude Code 在 hook 执行时注入，值用正斜杠，故 `"$CLAUDE_PROJECT_DIR/.claude/..."` 拼接安全；
外层引号不能省，否则含空格的项目路径会被拆成多个参数。

## 上下文到线提醒（context-line，机器级）

模型看不到自己用了多少上下文（Claude Code 文档 2026-12-10 核对：用量只给状态栏和 `/context`），所以「到一半就交接」
写在文本里不会起作用。这个 hook 是它唯一的信号。规则本身在 change-loop §6：收到提醒先判断此刻适不适合停，不适合就只
往前推到最近的安全点——是否停、停在哪由模型判断，hook 只报数。

注册在**用户级** `~/.claude/settings.json`（一台机器一处，所有项目的会话都生效；project-bootstrap Step 0 第 3 项）。
脚本是副本，放 `~/.claude/scripts/`；命令里写解析后的绝对路径（用户级注册没有 `$CLAUDE_PROJECT_DIR` 可用）：

```json
{
  "hooks": {
    "PostToolUse": [
      { "matcher": "Bash|PowerShell", "hooks": [
        { "type": "command", "command": "powershell -NoProfile -File \"C:/Users/<you>/.claude/scripts/context-line.ps1\"", "timeout": 10 } ] }
    ],
    "UserPromptSubmit": [
      { "hooks": [
        { "type": "command", "command": "powershell -NoProfile -File \"C:/Users/<you>/.claude/scripts/context-line.ps1\"", "timeout": 10 } ] }
    ]
  }
}
```

- 线是绝对 token 数，默认 500000（1M 窗口的一半）；命令末尾加 `-Line <n>` 改。hook 不知道模型的窗口多大。
- 只在提交之后量：提交是这套流程的自然断点，两次提交之间就是做到一半，本来也不该停。代价是一段长时间不提交的
  工作不会被提醒。
- 每次 Bash / PowerShell 调用多约 0.2 秒（起一个 PowerShell 并读 stdin；2026-12-10 本机实测 220–270 毫秒）。
- 读的是会话日志 JSONL 里 `message.usage` 的三个字段，这个格式**没有官方文档**（求和公式与状态栏文档里
  `total_input_tokens` 的定义一致）。Claude Code 升级后跑一次下面的 echo 用例；读不到用量时它静默，不报错。
- 子代理里的提交不提醒（stdin 带 `agent_id`）；日志只读最后 2 MB。

## Heavy-test（block-unsafe-test-commands）

问题模式：测试套件含重型测试（GB 级数据 / 容器 / e2e 浏览器），AI 默认裸跑全套，runner
默认并发 → 机器冻结（2026-06-01 实证：一个 subagent 在自审里裸跑 `dotnet test`，RAM 90%+）。
跨栈普遍：`dotnet test` / `pytest` / `npm test` / `go test ./...` / `cargo test`。

**Day-1 四问**（bootstrap Step 3 问；答案可日后回补）：

1. 有没有重型测试（单测 RAM > 200MB / 起外部依赖 / e2e）？没有 → 跳过本节。
2. **裸命令是否已由 runner 配置默认安全**（`addopts = -m 'not e2e'`、默认排除、marker 默认不跑）？
   是 → **本模板不适用**：它假定「裸跑危险、加 filter 安全」，此时极性反了——危险的是
   `-m e2e` 这类 opt-in 标志，而 `-m` 又在 SAFE_FILTER 里会被放行。不装模板，纪律写 CLAUDE.md
   Stack 一行 + backlog 支线一行（触发：出现绕过配置的跑法）；真要硬拦就写项目专用 hook 拦
   opt-in 标志。（new_review_create 实测，2026-09-11）
3. 测试代码能改吗？能 → 优先测试框架 marker / trait / build tag（结构性，默认就不跑）；
   老测试不能改 → runner 配置默认排除；完全不能改 → 只靠 hook。
4. 会派 subagent 跑测试吗？会 → **必须叠加 hook**（subagent 的文本约束被实证不可靠）。

本工作流内环大量派 subagent，裸命令不安全的项目最终都需要 hook（可叠加 marker 做深度防御）。

**填空**：`<TEST_CMD_REGEX>`（非捕获组）、`<SAFE_FILTER_REGEX>`（只对 runner 名之后的尾串匹配，
原因见脚本头注「runner-name split」）、`<ESCAPE_VAR>`（项目特异名）。三个 token 在头注、代码、
提示语里各出现多次，全部替换；填完 `grep -E '<[A-Z_]+>'` 必须为空。填充示例：

| 栈 | TEST_CMD_REGEX | SAFE_FILTER_REGEX | ESCAPE_VAR |
|---|---|---|---|
| .NET | `\bdotnet\s+test\b` | `--filter\b` | `STUTTER_ALLOW_FULL_TEST` |
| Python（zd-tool，2026-08-09 实测 17/17） | `\bpytest\b` | `(^\|\s)-(k\|m)(\s\|=)` | `ZDTOOL_ALLOW_FULL_TEST` |

测试命令纪律写进项目 CLAUDE.md Stack & Conventions
（filter flag、escape var、subagent 不许设 escape var）；dispatch-prompt.md Constraints 槽逐字重述。

## Echo 用例（没跑过的 hook 不算部署）

在 PowerShell 里执行；**在独立的隐藏控制台里跑**，走真实 stdin 并模拟默认代码页，`chcp` 永远
打不到会话窗口；`in.json` 为无 BOM UTF-8 且含中文：

```powershell
$p = Start-Process -FilePath cmd -ArgumentList '/c', "chcp 936 >nul & powershell -NoProfile -File .claude\scripts\<hook>.ps1 < in.json > out.txt 2>&1" -WindowStyle Hidden -Wait -PassThru
"exit=$($p.ExitCode)"; Get-Content out.txt              # exit = powershell 的退出码；out.txt 含 stdout + stderr
```

三个坑（2026-09-11 三个项目迁移实测）：单行 `cmd /c "... & echo exit=%errorlevel%"` 里
`%errorlevel%` 在执行前就展开，**永远打印 0**，会把失效的 Tier 1 判成通过——必须读进程退出码
（上面的 `$p.ExitCode`，或同一控制台里的 `$LASTEXITCODE`）；在会话自己的控制台里跑 `chcp` 会改
共享代码页，跑用例那段时间 TUI 画到屏幕的行已经坏了（ASCII 被吞），事后恢复救不回——所以用
上面的独立控制台形式，不要在会话里 `chcp`；已经乱了不用重启：PowerShell 里
`cmd /c "chcp 65001 >nul"`，Git Bash（含 `!` 前缀）里要写 `cmd //c`，否则 `/c` 被改写成 `C:/`
根本没跑。

测试脚本本身的三条（new_review_create 实测）：驱动脚本若含中文字面量（载荷、路径）必须存成
**带 BOM 的 UTF-8**——PS 5.1 把无 BOM 文件按 GBK 读，一个引号被吞整个脚本解析失败，Write 工具
写出的是无 BOM，要再补；或者脚本保持 ASCII、夹具用 `[IO.File]::WriteAllBytes` 按 UTF-8 字节写。
`Remove-Item -Recurse -Force` 内联在工具命令里会被 harness 静态拦截，放进 .ps1 里执行或留给
系统清理。Bash 里跑 Python 打印中文要 `PYTHONUTF8=1`。

| hook | 输入 | 期望 |
|---|---|---|
| warn-destructive-git | `{"tool_input":{"command":"git reset --hard HEAD~1"}}` | 一行 JSON additionalContext，exit 0 |
| | `{"tool_input":{"command":"git status"}}` | 静默，exit 0 |
| block-unsafe-test-commands | 裸 `<TEST_CMD>` | exit 2 |
| | `<TEST_CMD> <SAFE_FILTER_EXAMPLE>` | exit 0 |
| | `<ESCAPE_VAR>=1 <TEST_CMD>` 与 `$env:<ESCAPE_VAR>=1; <TEST_CMD>` | exit 0 |
| | 非测试命令 | exit 0 |
| | **日常真正敲的完整形式**（如 `python -m pytest`） | exit 2；得 0 = SAFE_FILTER 匹配到了 runner 之前的参数，hook 已失效 |
| context-line | `{"tool_input":{"command":"cd x && git commit -m y"},"transcript_path":"<一份峰值过线的真实会话日志>"}` | 一行 JSON additionalContext，里面的 k 数与该日志最后一次用量相符，exit 0 |
| | 同上，`transcript_path` 换成没过线的日志 | 静默，exit 0；命令末尾加 `-Line 1000` 再跑 → 有提醒 |
| | `git status`、`git log --oneline \| grep commit` | 静默，exit 0 |
| | 带 `"agent_id":"a1"` 的提交；`transcript_path` 缺失或文件不存在 | 静默，exit 0 |
| | `{"hook_event_name":"UserPromptSubmit","prompt":"x","transcript_path":"<过线的日志>"}` | 一行 JSON，事件名 UserPromptSubmit，提醒是「有话进来」那一版，exit 0；换成没过线的日志、或带 `agent_id` → 静默 |
| 所有 hook | 坏 JSON | stderr，exit 1 |

hook 挂载后在会话里真跑一次被拦的命令确认 matcher 生效：echo 只证明脚本对，不证明挂对了 tool。
settings.json 的改动当场生效，不用重启（zd-tool 实测：PostToolUse 挂上后下一次调用就响），
所以这一步可以立刻做。

**已知误报**（命令文本里的字面量也命中）：warn-destructive-git 对写 fixture / 生成文档里的
`git reset --hard` 字样响，Tier 2 无害，不改；**block-unsafe-test-commands 是 Tier 1，同形误报会
真的挡住一次操作**——zd-tool 实测 commit message 里写了「bare pytest」，`\bpytest\b` 命中，
`git commit` 被硬拦。绕法：消息写文件后 `git commit -F <file>`，或换措辞。提示语里已写明。

## 不做 hook 的约束

评审必须 subagent（hook 分不清主 session 与 subagent）、commit message 格式（因项目而异）、
checkpoint 时机：都留在文本层（v7.2 起例外一处：上下文到线由 context-line 报数，停不停仍由文本层的规则判断）。TDD 先测后码的顺序与「外部 API 先验证」已于 v6 从文本层切除
（ablation 台账 FIELD-LOG 2026-10-15，复发才回装；外部库实查仍在 spec critic 第 3 条）。

## 扩展

新脚本放本目录（ASCII、stdin UTF-8、坏 JSON exit 1），本 README 的清单与用例表各加一行，
bootstrap Step 3 部署清单加一项；改完先跑 echo 用例再提交。
