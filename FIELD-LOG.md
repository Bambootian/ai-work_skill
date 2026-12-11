# Field Log（实测日志，append-only）

> 工具包自身的 RED/GREEN 证据链，接棒 WORKFLOW.md 附录 H 的版本备注职能（WORKFLOW.md 已于 v5.2
> 退役，原文见 tag v5.1）。
> 记录纪律（README 修改约定的落地点）：改 skill 正文之前，证据先记入本文件（RED——
> 运行时失败、使用投票、官方指导均为合法形态）；改完补齐修复对照与验证证据，
> GREEN 观察项登记在对应条目里并带到期日，到期未回填即作废；skill 正文不放观察位（2026-10-15 起）。
> 2026-12-09 起观察不再写成等人回填的文字：发版前后各跑一次 `tools/readout.py`，对照表记在条目里。
> 绕规则的原话逐字记录——它们是 rationalization 表的原料。新条目追加在最上方。

## 2026-12-11 — v7.3 能力挂在信号上：需要时提醒人启用客户端自带的能力，连同写好的提示词

**状态**：见本条目末「状态」。

**用户方向**（2026-12-11，同一场会话里的原话）

1. 「不能单看当前的两个工程就说和我的形态不搭配，或许应该是通用考虑，在你认为需要的时候可以提醒我是否启用，并告诉我原因，
   我判断后批准打开。」（纠正 AI 说「Agent teams 和 swarm 与你的形态不搭」）
2. 「很多时候反斜杠命令纯靠人去想和判断是否要在说提示词时打开那几条反斜杠命令启用哪些功能，往往是有遗漏性的……这恰恰是
   我们工作流skill可以给到的提示，就你不用默认在全部的流程都无脑启用，这会很臃肿很大，但在你认为需要的时候可以提醒我是否
   启用，启用哪些，并告诉我原因，我判断后批准打开。」
3. 「你不仅要提示我这时候该启用什么功能，还得把启用这个功能，应该如何便写提示词也给我编好陈列出来……要么直接采纳然后复制
   发出，要么我自己再做一下小修改调整。」
4. 「提得太滥和该提没提确实都很重要，因此你在设计时，就提前尽量考虑好如何规避这两种情况，同时不要只想表面影响的那层，而要
   思考连带的二级，三级影响是什么，做到最好的失效以及缺陷的规避」

**RED**（v7.2 迁移后的头两天：一个项目的 7 场会话，2026-12-10 11:18 至 12-11 12:11 UTC，模型都是 Sonnet 5.5。用户这次点名
让读内容；读的是脚本摘要——人的发言全文、AI 的文字每段截 900 字、关键命令。标「读出来的」不是脚本数的）

| 现象 | 读数 |
|---|---|
| 等外部事件时，人在当轮询器 | 人来问「还有什么可做 / 就只剩等了吗」6 次（读出来的；读数脚本的「问进度」只数到 1 次）；7 场里 6 场以光写「继续」开场，开场第一件事都是现查外部机器。一次人追问之后 AI 改口「我上一轮判断得太保守」，起了本该自己起的演练。规则原文（change-loop §6）是「启动了一跑几天的任务（……由人定时来问）」 |
| 客户端自带的能力一次没用上，也一次没被提起 | 定时唤醒被调用 1 次后 AI 自己撤掉（原话「这不是 /loop 场景，那条定时唤醒没必要」）；子代理派发 0 次（基线 4.4 周 69 次）；选择题提问 0 次；多代理编排 0 次。AI 的原话：「两台机器都是自己跑的，我不在后台盯着。你回来时直接告诉我，我现查」 |
| 归人定的事用编号挂着 | 同一条「归你定」的事项在 5 次以上汇报里重复出现，两天没答（读出来的） |
| 恢复在途工作时多数没加载 skill | 7 场里 change-loop 加载 3 场，都在路由新工作时；续做在途卡的 3 场和做迁移的 1 场没加载。写在 skill 里、又要在「停下去等」那一刻起作用的句子，在这些会话里不在上下文里 |
| 到线提醒只在提交后量 | 4 场过线，4 次都在第一次提醒后停下交接（v7.2 条目里「没验证的」第一项至此有 4 个真实例）；提醒时的读数 531k–591k；1 次过线后一直没提交，人又派了活，AI 在约 54 万处开了新卡 |

**两端的能力对照**（2026-12-11 核官方文档：antigravity.google/docs 的 slash-commands、grill-me、boost、teamwork、swarm、
dynamic-workflows 各页；code.claude.com/docs 的 commands、workflows、agent-teams、hooks、skills 各页。两端都在快速变）：
Antigravity 的 `/run-workflow`、`/goal`、`/schedule`（同会话稍后唤醒）在 Claude Code 里是 Workflow 工具（可存成命令）、
`/goal`、`/loop`；`/grill-me` 的机制（一题几个选项、推荐项在前、可自填）就是提问工具；`/boost` 最接近 `ultracode:`；
`/teamwork`、`/swarm` 最接近实验性的 Agent teams。多代理编排在 Claude Code 里要用户明确开口才会跑；`/ship`、`/steward`
只能人敲。

**改了什么**

| 文件 | 改动 |
|---|---|
| `skills/change-loop/capabilities.md`（新，按需读） | 能力表：什么时候对表、一条建议的样子、规则三组（别提得太滥 / 代拟的提示词 / 别该提没提）、不用提醒直接用的两样、六行能力（信号、不算、拿不准时、怎么开、代价、怎么停、提示词模板、核实状态）、没核实先不进表的 |
| `skills/change-loop/SKILL.md` | §1 末加「路由时对一下能力表」；§3 同一错误重复那一条加一句（先请别家模型只读看，再对 E 行）；§6「启动了一跑几天的任务」去掉「由人定时来问」，新增一段「要停下去等、或写交接时下一步是等，对一下能力表」 |
| `templates/CLAUDE.md` | Hard Rules 加一条常驻指向 |
| `skills/value-review/SKILL.md` | ⑧ 加「能力表回头看」：粘读数、列本可以用上而没提的（最多三条）、静音的行列一次、客户端版本变了提一句重核 |
| `skills/project-bootstrap/SKILL.md` | description 加 v7.2；迁移段「v7.2 → v7.3」（项目侧两处） |
| `hooks/context-line.ps1`、`hooks/README.md` | 提醒多一句：本会话不再启用能力，下一步是等的把写好的提示词放在交接末尾 |
| `tools/readout.py`、`tools/README.md` | 四个数：人来问「还有什么可做 / 就只剩等」、建议次数、人发出的能力命令、其中此前 24 小时内没有建议的 |
| 契约、GUIDE、README、VERSION | 契约 §7 末「2026-12-11 修订」；GUIDE §5 对照、§6 归属；README 版本表 |

**四问**（GUIDE §1；这次是净增）

| 加的约束 | 替换掉了什么 | 热存储 | 防哪种失败 | 近几周在当前模型上出现过吗 |
|---|---|---|---|---|
| 能力表与三处对表 | §6「由人定时来问」半句 | skill +9 行；能力表按需读；项目 CLAUDE.md 常驻 +1 条 | 人当轮询器；自带能力没人想起来 | 12-10 至 12-11：人来问 6 次、6 场以「继续」开场、建议 0 次 |
| 归人定的事用提问工具成批问 | 无 | 写在能力表里 | 待定事项用编号挂着没人答 | 同两天：一条挂了 5 次以上 |
| 到线提醒多一句 | 无 | 0（线以下静默） | 到线交接时把该交给下一场会话的提示词漏掉 | 没出现过，是新机制的配套 |
| 读数四个数 | 无 | 0 | 滥提、漏提到期核不了 | v6 台账教训：17 行复发信号里 10 行判不了 |

**顺着推到二级、三级的失效，各挡在哪**（「规则 n」指能力表里的编号）

| 失效 | 一级 | 二级、三级 | 挡在哪 |
|---|---|---|---|
| 提得太滥 | 汇报里多出没用的建议 | 人不再细看，真该开的那次也被略过；或者看也不看就照发，多代理白跑，吃掉主线要用的额度 | 没命中就沉默、模板里不设栏（规则 1）；原因要有这一次的读数，提示词填不满就不提（2）；贵的拿不准不提（3）；一次最多一条（4） |
| 变成例行公事 | 每次路由都附一条 | 和 v7.1「每张卡排评审」同一条路：有栏就会被填，理由总写得出 | 规则 1、2；读数数建议次数 |
| 跨会话反复提 | 新会话不记得上次没采纳 | 两天 7 场会话就是 7 次同一句话，人学会跳过这个前缀 | 没采纳记进接手段一行（4）；同一行连续三次没采纳在项目参数里静音（6） |
| 提醒引起停顿 | 提完等答复 | 「不停下来等」被这条通道破掉；待定清单又长一截，把真要人定的事埋住 | 提完接着做两条路都要的部分（5）；不追问、不列进「待你定」（4） |
| 静音只增不减 | 某一行静音后再也不提 | 机制一路棘轮到全静默，人却以为「没提就是不需要」 | 每份汇总把静音的行列一次（6）；回头看照样对着全表看（14） |
| 该提的句子不在上下文里 | 续做在途工作的会话没加载 skill | 最该提的时刻（停下去等）恰好落在这类会话里：机制看起来在、实际不响 | 项目 CLAUDE.md 常驻一条；到线提醒带一句；提示词写进交接，由下一场会话的人直接发（11、12） |
| 漏了没人知道 | 当场无从发现 | 人以为 skill 会提醒，自己不再想着这些能力——把人不完美的警觉换成了看不见的 AI 警觉 | 读数数「人来问」与「人自己发了命令而之前没提」（13）；汇总回头看最多三条（14）；GUIDE 留对照，人自己也查得到 |
| 代拟的提示词越权 | 提示词里带了「到了就起下一段」 | 人照发等于人下令，等人点头的关口被一段 AI 自己写的话绕过；人越信任、看得越少，越容易发生 | 只许比现行规则紧，不把关口动作写进去（8） |
| 代拟的提示词写错 | 语法或前提不对，发了没反应或跑偏 | 人把失败记在这项能力头上，这一行连续没采纳被静音；或者对整张表失去信任 | 语法对过文档；每行注明真用过没有，没用过的说明是试验、上限取小、结果回写（9） |
| 定时现查给了假安心 | 电脑睡了，定时停了 | 人以为有人盯着，来得比以前更少，FAILED 躺得比人工轮询时还久 | 每次只报一行带 UTC 时间；代价里写明回来先看最后一行的时间；止损时刻必填 |
| 多代理互相覆盖 | 几个代理改同一个文件 | 静默丢改动，合并后测试可能仍然是绿的 | 信号要求各块不碰同一个文件；写文件的各占一个 worktree（10） |
| 多代理的花费看不见 | 子代理的用量读数脚本数不到 | 成本读数显示更省了，实际更贵 | 代价行写明；模板带代理数上限；tools/README 的局限里有 |
| 用了多代理，检查跟着变 | 以为「几个代理互相看过」就算评过 | 触发表上的检查被悄悄替代，或者反过来多评一轮 | 合并后的检查照触发表，不多一道也不少一道（10） |

**这次 AI 自己定的**（用户没有逐条表态，可否决）

1. 版本叫 v7.3。
2. 第一版六行的选择，和各行的门槛数字（半小时、5 个对象、3 块、两种修法）。
3. 贵的拿不准不提，便宜的拿不准就提。
4. 人没发那段话就算没采纳，不追问；同一行连续三次没采纳就在本项目静音。
5. 代拟的提示词只许比现行规则紧，不写关口动作。
6. 常驻的指向放在项目 CLAUDE.md 的 Hard Rules——因此有迁移段、有版本号。
7. 定时现查：这场会话干过活了就建议在新会话里发。
8. 同族评审顶上时基线不推进，欠检查那一行留着。
9. 「打破再修」之前先请别家模型只读看一遍。
10. 提问工具成批问、只读子代理算「直接用」，不走提醒。
11. `/batch`、`/advisor`、`/btw`、云端定时、推送通知没核实，先不进表。

## 2026-12-10 — v7.2 上线第一天的三处修补：检查挂在事件上、全套测试的节奏、上下文到线交接、卡的粒度

**状态**：仓库内改完，同日部署到机器（三个 skill 副本、版本标记 `v7.2`、机器级钩子、三份全局规则文件第 10 句）。
两个已迁到 v7.1 的项目**没有动**，下次开会话时按 project-bootstrap 的「v7.1 → v7.2」段自己迁。tag `v7.2`，未 push。

**用户裁定**（2026-12-10，原话在契约 §7 末「2026-12-10 修订」）：线定在 50%，收到提示后 AI 自己判断适不适合立即停，
不适合可以往前推一段，但这一段只为找合适安全的时机交接；卡是以前 change 的大概念，但不那么琐碎细小；全套测试只在
真跑、部署、交付前和会话收尾跑；现在就出 v7.2。

**RED**（v7.1 部署当晚，一个项目的一场会话，约 80 分钟；用户三条原话与取证在知识库收件箱 `2026-12-10-000723-…-c107`）

| 现象 | 读数（来自那场会话的日志与提交） |
|---|---|
| 不叫停就一路做，没有按用户的 50–60% 换会话 | 上下文 5.3 万 → 70.2 万 token；过 50 万在第二张卡中途，61 万时又开了第三张卡；全程没提过上下文。12 个提交、48 个文件、约 3,000 行 |
| 三件事三张卡 | 路由之前的原话：「这四件我都按 change-loop 立卡」（第四件是可选的只读小脚本）。三张都改了主 spec；其中一张是对已交付东西的小修补，预算半个工作段 |
| 每张卡都排评审 | 三张卡任务清单末项都是「第 N 行评审、Close、归档」；一张把出口写成「Verify 全绿＋评审过」；一张排了 spec 自检加实现评审两次。收尾原话：「三件还都没过 Codex 评审，所以哪一件都还不能算收卡」。被用户问了之后改成一窄、一合并、一不送，并说其中一张的检查行「是习惯性写的，没真想过『评哪件事』」 |
| 全套测试每卡跑 | 三张卡的 Verify 都写了全套；80 分钟跑了 4 次，每次约 4.4 分钟（后台跑） |
| 流程抱怨没进知识库 | 用户那句「你判断这几个卡都需要走独立评审？」那场会话没有存 |

**原因**（AI 的诊断）

- **上下文**：v7.1 去掉「任何检查之后收工」后，剩下的停点没有一个和上下文有关；契约 §2.7 当时写「AI 能不能看到自己用了
  多少上下文没核实，到线提醒不承诺」。12-10 对 Claude Code 文档核实：模型收不到用量信号（只给状态栏和 `/context`）；
  hook 的 stdin 带 `transcript_path`，PostToolUse 能用 `additionalContext` 给模型塞一句。
- **卡**：字面合规。直办的门槛是「没碰长期契约（主 spec…）」，而主 spec 写到场景粒度的工程里，任何行为修补都要动 spec，
  直办永远走不通，压过了同一段里的「修补不另立卡」。卡的量级 skill 里只有一句「一个看得见的结果」，没有参照。
- **评审**：规则说检查只看触发表，但卡的模板把它绑回了卡上——契约里有 `Checks:` 行（写「在什么时机跑」）、出口写
  「触发了的检查没跑成 → DONE-ungated」、Close 要抄检查结果。于是评审成了每张卡的最后一个 task，逐片评审从卡这条路
  回来。「先说为哪件事」拦不住：模型总写得出一句像样的理由，说的是性质（会悄悄错），不是事件。
- **全套测试**：「绿」没有定义，skill 和知识库里都没有用户关于全套节奏的话，模型取了最保守的读法。
- **帮凶**：立第一张卡之前读了一张 v7.0 的归档卡当样子。

**各项目汇总里的 `工具包:` 行**：两个项目自 12-09 收割之后没有新汇总，同上一条目，不重抄。

**改了什么**

| 文件 | 改动 |
|---|---|
| `skills/change-loop/SKILL.md`（18,654 → 21,678 字节） | §1 直办门槛改为「没改接口、数据格式、预登记口径」，补规则补场景照样直办；卡的量级（以前十几个 change 的一块）、立卡前一问、逐件路由；照模板写不照旧卡抄。§2 `Checks:` 只写事件在卡内的；Verify 不把全套当例行项；spec 自检进循环前派不出去就不补派。§3 绿的定义与全套的四个时机。§4 新增「检查挂在事件上，不挂在卡上」与「欠检查」行；「先说为哪件事」收紧为具体事件。§5 Close 与出口态对应改。§6 停点加「上下文到线」一段 |
| `templates/change.md`、`backlog.md`、`CLAUDE.md` | `Checks:` / Verify / Exit / Tasks 提示；Now「悬而未决」里的「欠检查」行格式；Enforcement 行提到机器级提醒 |
| `hooks/context-line.ps1`（新）、`hooks/README.md` | 机器级 PostToolUse：`git commit` 之后读会话日志里主线最近一次回应的用量，过线提醒；说明、注册片段、echo 用例 |
| `skills/project-bootstrap/SKILL.md` | Step 0 第 3 项装机器级钩子；「v7.1 → v7.2」迁移段（在途卡里只剩评审的挪成欠检查后照收；Toolkit 行） |
| 三份全局规则文件第 10 句 | 末尾加到线例外一句（三份同文）；原文备份在 `docs/evidence/2026-12-10-v72-first-day/raw/global-rules-backup/`（只在本机，含改前的 `settings.json`） |
| 契约、GUIDE、README、VERSION | 契约 §2.7 订正并在 §7 末加「2026-12-10 修订」；GUIDE §2 / §5；README 版本表 |

**四问**（GUIDE §1；这次是净增，照实写）

| 加的约束 | 替换掉了什么 | 热存储 | 防哪种失败 | 近几周在当前模型上出现过吗 |
|---|---|---|---|---|
| 上下文到线交接 | 契约 §2.7「不承诺」一句 | skill +5 行；全局规则 +246 字节 ×3；hook 0 上下文（线以下静默） | 长程任务一路跑到自动压缩 | 12-09 当晚（Sonnet 5.5）；基线里上下文峰值中位 74 万、64 万 |
| 检查挂在事件上 + 欠检查行 | `Checks:` 的「在什么时机跑」、出口的「触发了没跑成」 | skill +6 行 | 逐片评审经由卡回来 | 12-09 当晚：三张卡排了四次评审 |
| 绿的定义与全套节奏 | 无（原来没有定义） | skill +2 行 | 全套当每卡例行项 | 12-09 当晚：4 次 |
| 直办门槛与卡的量级 | 「没碰长期契约（主 spec…）」 | skill +5 行 | 小修补被立卡；按代码片立卡 | 12-09 当晚：1 张；契约列的 RED 事件「小交付仍被立卡」 |

**验证**（2026-12-10，本机，Claude Code 2.1.337）

- echo 用例 9 条全过（按 hooks/README 的独立隐藏控制台配方；仓库里的脚本与装到 `~/.claude/scripts/` 的副本各跑一遍）：
  拿那场会话的真实日志，提醒里报 702k，与日志最后一次用量 702,154 相符；没过线的日志静默，加 `-Line 1000` 有提醒；
  `git status`、`git log | grep commit`、子代理里的提交、日志缺失都静默；坏 JSON exit 1。脚本 0 个非 ASCII 字节。
- 现场探针：在本仓库临时挂一份 `-Line 1000` 的注册，下一次 `git commit` 之后提醒文本出现在会话里（读数 264k 与实际相符），
  随后撤掉。用户级注册另用哨兵行确认过被加载、每次 Bash 调用后执行。
- 每次 Bash / PowerShell 调用多 220–270 毫秒（线以下、非提交路径）。
- 三个 skill 副本与仓库 `diff -rq` 一致；`settings.json` 合并后是合法 JSON，原有键都在。
- 独立读者：一个没看过过程的 Sonnet 5.5 子代理只读部署后的 change-loop 与卡模板，对一个虚构的同构场景（等长跑的两天里
  排了三件事：给运行器加暂停开关、落专家给的筛除规则、修已交付首页的一行统计）作答——两张卡加一件直办，开工前说的是
  「逐件路由」；卡的 task 里没有评审也没有全套；全套 1 次（会话收尾）；评审本会话 0 次，写了两行欠检查；代码写完、离真用
  还有一周的卡照收，出口 DONE；task 做到一半收到到线提醒 → 收完手上这个 task、跑一次全套、写接手、停下，不接第三件。
  对照 12-09 当晚：三张卡、四次评审排队、四次全套、过线后又开一张卡。**这是纸面作答，不是真会话。**
- 它指出的三处拿不准：spec 自检在触发表里没有行号（它借了第 4 行；v7.1 原有的写法，没改，记为候选）；有在途卡时排队的
  直办记在哪（它写进了接手段；没改）；「演练都是这张卡的 task」和第 2 行「先小规模演练」撞车（这是 v7.2 新写的句子，
  已把「演练」改成「脚本」——真机演练属于起跑前的检查，不该把卡拖着不收）。
- **没验证的**：到线之后模型在真会话里的实际行为（会不会判断、推到安全点就停、不接新事）——要等一场真的过线会话；`-Line` 对
  200k 窗口模型的取值没试；钩子读的日志字段没有官方文档，Claude Code 升级后要重跑 echo 用例。

**这次 AI 自己定的**（用户没有逐条表态，可否决）

1. 只在 `git commit` 之后量，不在每次工具调用后量（提交是自然断点；代价：长时间不提交的一段不会被提醒）。
2. 线用绝对 token 数 500000，不按窗口百分比（钩子不知道窗口大小）。
3. 钩子装在用户级配置，一台机器一处，所有目录的会话都生效（包括不走这套流程的目录）。
4. 直办门槛的收窄：给已有 Requirement 补规则或场景算直办（用户说的是卡的大概念，门槛的具体画法是 AI 定的）。
5. 「欠检查」记在 backlog Now 的「悬而未决」里，不新开段；项目文件格式因此没变。
6. spec 自检进循环前派不出去就不补派。
7. 内核第 10 句的补句措辞（用户定的是规则，句子是 AI 写的）。
8. 不调小自动压缩窗口（沿用契约 §2.7；用户这次也没有要求调）。

**怎么知道有没有用**（12-30 对照读数时一起看；窗口本来就从 12-10 起，量到的就是 v7.2）

- 该出现的：上下文峰值过 50 万的会话里，有到线之后的交接提交，且之后没有新开卡。脚本数得出：会话峰值与其后提交主题。
- 该降的：每个主线步的卡数、送审次数（`Reviewed:` 行）、全套测试的调用次数。
- 复发信号：到线后仍开新卡或接新事；卡因为等评审拖着不收；一张卡的 task 里又出现「评审」；直办被用来改接口或数据格式。
- 钩子误报或太吵（每次提交都提醒而停不下来）→ 先看是不是「往前推」被滥用，再考虑提醒只发一次。

## 2026-12-09 — v7.1 检查跟着事件走：触发表、直办与探索、评审收敛、不该停就不停、去 8 KB、读数脚本（v8 设计第一步）

**状态**：仓库内改完；内核十二句已写入三份全局规则文件；**2026-12-09 按用户指示部署到机器，并迁移了小分子、
new_review_create 两个项目**（见「内核写入」「部署补记」两段）。tag `v7.1`。

**用户裁定**：`docs/specs/2026-12-09-v8-event-triggered-design.md` §7（十条）。另有同日两条：部署时机由用户定；其余按上一个
会话的倾向办（第一步叫 v7.1、第二步叫 v8.0；两个脚本放 `tools/`；读数脚本第一步只读 Claude Code 的日志；push 等用户说）。

**RED**：契约 §1（两个项目的提交构成、卡的数量与大小、免评审比例、回测）与 §1.2（五条老假设对上一个月的运行记录），
不在这里重抄。取证脚本在 `docs/evidence/2026-12-09-v8-audit/scripts/`。

**各项目汇总里的 `工具包:` 行**（改 skill 前按 README 修改约定收割；只转述，不带项目内部代号）

| 来源 | 说的是什么 | v7.1 怎么处置 |
|---|---|---|
| 小分子 11-29 | 没有「哪种改动必须跑哪个重验证」的机制：改了续跑路径而没做整线演练，三片之后才暴露 | 触发表第 2、3 行：真跑之前对累计改动评审一次并先小规模演练 |
| 小分子 11-29 | 大投入门槛没有机械触发，靠自己想起来 | 机械信号 c（某主线步卡数 ≥ 预估 2 倍） |
| 小分子 11-29 | 变异的范围与抓它的测试不在同一目录时静默存活 | 未处理：是项目自己的脚本；v7.1 起变异只在评审点名时做 |
| 小分子 12-04 | 给专家的文字与检查器每次要两轮才收敛；检查器的限定语要人工同步 | 部分：第 1 行由没看过过程的读者读一遍、送审封顶两轮；「改结论绑定同步改检查器」没有机制，未处理 |
| 小分子 11-29、12-04；综述 11-13 | backlog 每期贴着 8 KB，写 Now 多两行就触线 | 去掉上限与 hook |
| 综述 11-13 | spec critic 还在后台跑就开始写代码 | 未处理：1 次，记为候选 |
| 综述 11-27 | 项目自己的编排 skill 里变量被覆盖 | 不属工具包 |
| finance_tool 10-19、10-21 | 嵌套会话里跑反方 `claude -p` 要 `env -u CLAUDECODE`；人已裁定重锚定时 project review 前两项退化成记录 | 未处理，记为候选 |
| zd-tool、sports、energy | 停在 v5.5，汇总是旧格式，没有这一行 | — |

**基线读数**（`tools/readout.py`，2026-12-09 跑；提交窗口自项目采用起，会话日志自 11-09 起——更早的本机没有。
两列依次是小分子、new_review_create。原始 json 在 `docs/evidence/2026-12-09-v8-audit/raw/baseline-*.json`，只在本机）

| 读数 | 小分子（提交自 10-27） | new_review_create（提交自 10-15） | 方向 |
|---|---|---|---|
| 提交总数 | 1,453 | 908 | — |
| 只动流程文件的提交 | 428（29.5%） | 328（36.1%） | 该降 |
| 动到产品代码的提交 | 254（17.5%） | 96（10.6%） | — |
| 归档的卡；每活跃日 | 226；6.6 | 89；2.9 | 该降 |
| 卡的大小：中位 / p90 / 合计（字节） | 13,149 / 28,004 / 3,657,686 | 14,071 / 39,573 / 1,602,782 | 该降 |
| 超过 40 KB 的卡（v7.0 自定的红线） | 11 | 8 | 该归零 |
| 卡最多的几个主线步；卡数 ≥10 的步 | 26、25、20、19、16；7 个 | 35、12、11、8、6；3 个 | 该降 |
| 写明免评审的卡 | 62（27.4%） | 45（50.6%） | 这一行 v7.1 起作废（改记写了 `Checks:` 的卡） |
| 规则文件（字节，窗口首 → 尾） | 11,563 → 15,755 | 8,689 → 12,652 | 只记，看三期 |
| backlog.md（字节） | 7,967 | 8,009 | 只记；连续两期翻倍才查 |
| 主 spec；场景 | 869 KB；926 | 993 KB；1,255 | 只记 |
| 日志覆盖；会话；压缩次数（发生在几个会话里） | 4.4 周；68；7（5） | 4.3 周；30；2（2） | 只记 |
| 上下文峰值：中位 / p90（token） | 738,953 / 928,636 | 643,393 / 834,853 | 只记 |
| 人每天发言（中位）；AI 停下到人回应（中位） | 18 次；4.6 分钟 | 10 次；5.2 分钟 | 只记 |
| 光写「继续」：合计 / 新会话开场 / 离开 4 小时以上回来 / 会话中途 | 87 / 47 / 4 / 36 | 15 / 10 / 2 / 3 | 会话中途的该降 |
| 会话中途的「继续」：每周；之前空等中位；合计 | 8.1；9.5 分钟；13.3 小时 | 0.7；6.2 分钟；3.6 小时 | 该降 |
| 问进度（每周） | 52（11.7） | 17（4.0） | 只记 |
| 查 backlog 大小（每周）；8 KB 提醒 hook 真触发（每周；另：hook 报错） | 381（86.0）；334（75.4；56） | 83（19.4）；101（23.6；0） | 该归零 |
| 送审：`codex exec` 或评审脚本的调用（每周）；子代理派发 | 164（37.0）；69 | 252（58.8）；117 | 送审该降 |

与契约 §1、§1.2 的出入：
- **压缩次数契约多算了一倍**（14、4 → 实为 7、2；合计 18 → 9）：取证脚本把每次压缩的两条日志标记各数了一遍。已订正契约
  §1.2 与 §2.7，结论方向不变（会话几乎不压缩）。
- **会话日志是滚动的 30 天窗口**：Claude Code 默认删掉 30 天前的会话日志。当天上午第一次跑还是 70、32 个日志文件，与契约
  逐项对上（发言 612 / 292 次、「继续」91 / 16、查 backlog 大小 405 / 90、`codex exec` 84 / 238）；下午定稿时最老的几个
  已被清掉，剩 68、31 个，上表是定稿这一次的数，和存下的 json 一致。所以基线必须当时存 json，
  以后对照看每周的数（读数脚本已改成这样），窗口不要超过 30 天。
- **送审次数的口径变了**：契约数的是命令里字面的 `codex exec`（84、236）。小分子的评审多数是经项目里抄的评审脚本发出的，
  字面数不到；v7.1 之后改走共用运行器，字面的 `codex exec` 会掉到接近 0。现在把评审脚本的调用一起数（164、
  252），另外每轮评审在提交正文记一行 `Reviewed:`，读数脚本也数它——这一项不依赖用哪个工具送审。
- 「提醒 hook 触发」契约写 396、106，是按字面匹配的；现在只数真触发的记录，另分出 hook 自己报错（没跑起来）的次数。
  会话中途「继续」的空等中位，契约写 12 分钟是连同隔了 4 小时以上的一起算的。new_review_create 的提交数多 10（当天还在提交）。
- 不靠日志的几项逐项对上：提交构成、卡数与大小、主线步卡数、免评审比例、规则文件、主 spec、超 40 KB 共 19 张。

**v6 台账第 7 项（核复发信号，到期 2026-12-31）——在 v7.1 之前用同一个脚本做掉**。口径：两个项目 11-09 至 12-09 的日志、
采用以来的归档与汇总；只计数。

| v6 切除项 | 怎么核的 | 读数 | 结论 |
|---|---|---|---|
| 5 次迭代上限 + stuck 三判据 | 代理：失败注记 ≥3 条的卡 | 315 张里 1 张 | 未见复发（代理指标，不等于「同一签名」） |
| 每 change 默认先 brainstorm | 上界：出口写 WITHDRAWN 的卡 | 0、2 张；两张的出口行都看了：一张是做图路线失败留档，一张是外部要求变了 | 未见「因意图误读整体撤回」 |
| Outcome 三分类 | 汇总 ① 为空的期数 | 11 份里 0 份 | 未复发 |
| 支线计数 + 主线段审批 | 人的发言里出现「钻牛角尖」 | 小分子 1 次（11-19）；此前最近一份汇总（11-12）的信号行全是未命中 | **复发 1 次**。v7.1 的定点处置：加按卡数的机械信号 c，不恢复计数 |
| 「最不满意」首问 | 末行未答的期数；人在汇总之外提流程问题 | 11 份里 10 份未答；契约 §1 记有 12-02 一次，上一行 11-19 一次 | **复发**：这条通道没起过作用。v7.1 删末行，改为抱怨当场存知识库 |
| 「这次简单不算」反驳句 | 免评审理由里出现「简单 / 明显 / 小」 | 107 张免评审里 0 张 | 未复发 |
| 每迭代恰好一个 task；先写失败测试；重生成 tasks；R2 人批准；观察位 #4–#6；Errata 仪式名；假设靠读取验证；R0 数值；Next 行等三项；Hard Rules 两句 | — | — | **判不了**：这 10 行的复发信号要逐条读评审发现或人的裁定才能定，没有可计数的来源 |
| openspec-config 两句 | — | — | v7.0 起失去对象 |

17 行里脚本或计数能判的 6 行（未复发 4、复发 2），判不了 10 行，作废 1 行。v7.0 台账顺带数得出的：缺 Loop Contract 的卡 0、
缺 Route 行的卡 0（未复发）；超过 40 KB 的卡 19 张（「连续 >40 KB」复发，当时没人知道）。**教训进了 README 修改约定：
复发信号要写成脚本数得出的，否则到期也核不了。**

**修复（v7.1）**

| 文件 | 改动 |
|---|---|
| `skills/change-loop/SKILL.md` | 开头分开「纸面工作量」与「检查」；§1 R0 放宽为直办（一次会话能做完的交付与修补，不立卡，`deliver:` 提交；触发了检查就把第几行写在提交正文里）、新增探索（一页卡三行）、拿不准从轻、一张卡 = 一个看得见的结果、拆步时写预估卡数；§2 删「≤5 条、超过即拆」，契约头 `Checks:` 行取代 `Critic:` / `Gate:`，新增「决定进账本，硬线指得到账本」（人的话逐字记、AI 定的也编号、指不到编号的当 AI 的默认做法），Spec 自检改为命中信号才派；§4 整节重写为触发表六行 + 评审四条收敛 + 评审记录（提交正文的 `Reviewed:` 行，按范围找基线，没评过的范围评全文）+ 共用运行器，删「动产品代码至少一个 reviewer」；§5 Close 写 `Checks:` 结果行，探索卡的收尾，旧卡按旧格式收尾；§6「收工」改为「下一步清楚就接着做」+ 四种停下的情况 + 自然断点写新接手段（没敲定的不写成决定）+ 自动压缩只是兜底 + 人的流程抱怨当场存知识库；description 加交付、探索、对外与真跑前 |
| `skills/change-loop/dispatch-prompt.md` | Model 槽：评审与反方别家模型优先、指向共用运行器；Reviewer 变体重写（评累计改动、[blocking] 只限四种且说得出怎么触发、其余 [limit]、要近邻输入、点名可能不会红的测试、最多送审两轮、对外文字的读者）；critic 沿用同一标准；回报分已定与没敲定 |
| `skills/value-review/SKILL.md` | 机械信号 c；汇总八段：① 加 `deliver:` 提交、③ 删 `wc -c` 并加减法两清单、⑥ 没敲定的不混进 ②、⑦ 同时存知识库、⑧ 成本读数（读数脚本，json 留作下期基线）；删末行「最不满意」；共同规则加抱怨当场存 |
| `skills/project-bootstrap/SKILL.md` | hooks 3 → 2；brainstorm 产出加预估卡数与对外花钱关口；新增 v7.0 → v7.1 迁移段（注销 hook 并删脚本副本、加关口段、删项目里与新规则冲突的句子、backlog 头部句、在途卡按旧格式收尾） |
| `templates/CLAUDE.md` / `backlog.md` / `change.md` | 加「对外与花钱关口」段、Enforcement 两个 hook、Session Start 读接手段；backlog 去 8 KB、Now 只在主线位置变时改、主线行加预估卡数；change 模板 `Checks:` 行、接手段、探索卡说明、去决定条数上限 |
| `hooks/warn-backlog-size.ps1`（删）、`hooks/README.md` | 清单 / 注册片段 / echo 表同步（3 → 2）；注明这一个的旧注册要注销 |
| `tools/readout.py`、`tools/codex_review.py`、`tools/README.md`（新） | 读数脚本：一条命令，只计数，`--json` 存、`--baseline` 对照；共用 Codex 只读评审与反方运行器：读周额度到线即停、整组断网开关、`.cmd` 外壳解析、超时杀进程树、发出后无事件按卡住重试一次 |
| `GUIDE.md`、`README.md`、`VERSION` | v7.1：头注、§2 速查、§5 接口表与 v7.0 → v7.1 对照表、§6 归属表；README 目录、修改约定（观察改用读数脚本）、版本表 |
| `docs/specs/2026-12-09-v8-event-triggered-design.md` | 状态行；订正压缩次数两处 |

**删除台账**（去掉的 → 它防的失败 → 复发信号）：照契约 §3 的表，不重抄。v7.1 实际去掉的是其中这几行：每个动产品代码的
change 至少一个 reviewer；「决定超过 5 条就拆」；「拿不准取高一级」；backlog 的 8 KB 上限与提醒 hook；「任何检查之后收工」；
靠事后回填的文字观察位；汇总末行「最不满意」；默认全跑变异、AI 评分当门槛。表里另外两行（backlog 的 Now 段、项目文件里的
工具包规则与版本行）属第二步，v7.1 没动。复发只定点装回那一条，并记当时模型（本次改动时的会话模型：Claude Fable 5.2）。

**实施时我定的几处**（契约没写到的落地选择，可否决）

1. 契约头用一行 `Checks:` 取代 `Critic:` / `Gate:` 两行。这动了 GUIDE §5 接口表；按用户「第一步叫 v7.1」沿用 minor 编号。
   没有别的东西解析旧的两行，在途的旧卡按旧格式收尾。
2. Spec 自检保留「按内容判定」，但服从「写不出为哪件事就不跑」：命中新数据契约 / 架构决策 / 预登记口径 / 花真钱真跑才派。
3. 「自上次评审以来的累计改动」怎么找：每轮评审在紧接着的提交正文里记一行 `Reviewed: <hash>｜<范围>｜…`，基线按范围
   从 `git log` 里找；这个范围从没评过就评现状全文。（初稿是 Close 里一条不分范围的「评审到 `<hash>`」，独立评审指出
   它会让没评过的代码被跳过，已改。）
4. 机械信号 c 里没写预估的主线步，按大投入门槛（默认 5 个）当预估。按这个口径，基线里两个项目已有 7 个、3 个步过线；
   信号只看还没打勾的主线步，已经做完的步不回头亮（否则部署后第一份汇总会为历史上的步派一次反方）。
5. 第一步里交接写在 change 的「接手」段，backlog 的 Now 只在主线位置变时改（Now 到第二步才取消）。
6. 评审标注 `[nit]` 改名 `[limit]`（已知限度）。
7. 决定账本就用项目已有的那本带编号的（两个项目都有，路径不同），没有才用 `docs/decisions.md`；历史条目不补标「人定 / AI 定」。
   这改掉了 v6「decisions 只收四类人裁定」：契约 §2.3 要求决定都进账本并编号。

**验证（2026-12-09）**
- 读数脚本：两个项目各跑一次，与契约读数逐项对照（上面「出入」一段）；`--baseline` 对照跑通；在没有卡、没有主 spec 的
  仓库（本仓库）上跑通。
- 评审运行器：用替身程序经 `.cmd` 外壳启动，五种情况——额度到线停（真读到本机周额度 90%，退出码 3）、正常完成（0）、
  卡住一次后重试成功（0，两次尝试）、连续卡住（4）、超时（4）——每次之后替身进程残留数为 0；`--dry-run` 打出的命令含
  整组断网开关。当天周额度读数正好在 90%，用户把停止线提到 95% 之后对真的 Codex（0.170.0）跑了一次暗号探针：
  暗号读对、没有搜索工具、`curl.exe` 返回 000、写文件被拦、事件流 0 条搜索事件，31 秒，退出码 0。
- 独立评审（fresh-context，只读，只给契约与三次提交的 diff；约 21 万 token、10 分钟），按 v7.1 自己的收敛规则办：
  必修 4 条全部成立并已修——① 不分范围的「评审到」水位线会跳过没评过的代码 → 改为按范围的 `Reviewed:` 提交记录；
  ② 不立卡的直办触发检查时没有地方写 → 写在 `deliver:` 提交正文；③「硬线指到账本」做成了契约明文不采用的那种
  （AI 的决定不编号、只留在卡里），且没有要求把人的话记进账本 → 按契约 §2.3 重写；④ 读数脚本的送审次数只认字面
  `codex exec`，部署后会假性归零 → 见上面「口径」一条。已知限度 8 条：顺手改了其中说法不清的几处（路由时也看信号 c、探索卡的
  出口态、在途旧卡的评审跑不跑、停下清单补 SPLIT 与看样本、GUIDE 残留的 gate 措辞、运行器停止线取项目参数、无知识库时的
  退路、迁移段补评审脚本副本），**留着没改的**：接手段没有「已经定的」一块（契约定的就是三块）；「接手」没列进接口段名；
  bootstrap 通用动作里还提 backlog 瘦身（历史迁移用）；迁移段没同步项目 Hard Rules 里「gate 评审」的措辞；信号 c 只数
  已归档的卡。
- 第二轮（也是最后一轮，同一位读者，只看四条必修的修复；约 26 万 token、4 分钟）：四条都判为已关闭，另指出修复留下的
  两个口子，都说得出触发情形，照修、不再送审——① 按范围找基线时，子目录的记录会被上级目录的查找命中 → 写明只有范围
  盖住这次要评范围的记录才算基线，第二轮的记录不推进基线；② 迁移后账本里没标谁定的旧裁定会被当成「指不到」而可以自行
  放宽 → 旧条目一律按人定的对待。顺手改了 BASE 的说法、直办的 `Checks` 写在哪、「人或专家给的话」收窄为裁定、要求、硬线。
  **留着没改的**：迁移后每个范围第一次触发都按现状全文评，不认 v7.0 做过的评审，两个老项目首次真跑前会有一次较大的
  送审；没有文件改动的直办没有 `deliver:` 提交可写；账本编号与主 spec 的 Decision ID 是两套号。
- 陈旧锚点 grep（`8KB`、`backlog-size`、`wc -c`、`Critic:`、`Gate:`、`底线`、`收工`、`最不满意`、`取高一级`、`≤5`）：
  skills / templates / hooks 里只剩 bootstrap 迁移段、hooks/README 退役注、change-loop「旧卡按旧格式收尾」与 value-review
  「不再追问」这几处有意保留的。
- 尺寸（字节，v7.0 → v7.1，两轮评审的修复之后）：change-loop 11,546 → 18,654（多出来的是触发表、四条收敛、评审记录、
  决定账本、断点与交接；v7 的「≤11.5 KB」线随契约 §1.2 第一条不再守）；dispatch-prompt 5,780 → 7,478；value-review
  6,999 → 8,847；project-bootstrap 11,900 → 13,952；模板 CLAUDE.md 2,595 → 3,177、backlog 2,028 → 2,237、change 2,267 → 2,935。

**内核写入（2026-12-09，用户原话「十二句照写」）**：三份全局规则文件各加同一段（十二句逐字取自契约 §2.3；三份那一段的
sha256 前 12 位都是 `d154d0492d3b`），现有句子动 5 处，其余一字不动：Claude 那份删「R0 级改动直接做，不等批准」（重复）；
Codex 那份删「先给影响与结论……」（重复）、「不要因为假想风险……」前加「除工作约定第 5 句列的四种情况外」、「全局规则
维护在 canonical AGENTS.md……」换成「工作约定那一段三份同文，改一处同步另外两处」；Gemini 那份删「涉及多文件修改……
待确认后再动手实施」，同段下一句与段名连带改写。写入前的三份原文备份在 `docs/evidence/2026-12-09-v8-audit/raw/global-rules-backup/`
（只在本机）。Codex 那份的列表符是「-」加不换行空格、几条挤在一行，照原样没动。**注意**：部署之前，全局十二句与机器上
的 v7.0 skill 有两处说法相反（「接着做」对「任何检查后收工」；「先说为哪件事」对「每个 change 至少一个 reviewer」）。

**部署补记（2026-12-09，用户原话「Codex 周额度的停止线限制从90%提到95%，然后你对共用评审运行器跑一次真的codex测试看看，
然后就部署两个项目吧」）**
- 运行器默认停止线 90% → 95%；真跑一次通过（见「验证」）；tag `v7.1` 打在这之后的提交上。
- 机器级：`skills/{change-loop,project-bootstrap,value-review}` 覆盖复制到 `~/.claude/skills/`，`diff -rq` 三目录一致；
  `~/.claude/my-work-skill.toolkit-version` = `v7.1`（4 字节，无 BOM）。
- 两个项目各一个文档提交（主题 `chore: migrate toolkit v7.0 -> v7.1`，未 push；小分子 `1ae5eb68`，new_review_create `52c91b37`），
  按 bootstrap「v7.0 → v7.1」段做：注销 `warn-backlog-size` 并删脚本副本（settings.json 各剩 destructive-git 一个 hook，
  JSON 校验过）；CLAUDE.md 加「对外与花钱关口」段（从各自已有的项目约束与项目参数起草，没有新立规矩）、Hard Rules 写明
  决定账本的路径（小分子 `docs/handoff/decisions.md`，new_review_create `docs/decisions.md`）、Session Start 读接手段、Enforcement 行、
  Toolkit 行 v7.1；backlog 头部句去掉 8 KB；账本头部写明此后每条标人定 / AI 定、此前没标的按人定的对待。迁移前两个项目的
  工作树都是干净的；小分子没有在途的卡，new_review_create 有一张，按旧格式收尾。
- **没有替用户改的三处，都写进了各自 backlog Now 的待确认**：① 两个项目新加的关口段是 AI 起草的，待过目；② 小分子的
  Codex 90% 线是人定的（云机运行期 AI 调用，写在程序里，全量任务在跑）——只在项目参数里加了「本机送审的停止线 95%」，
  云机那条没动；③ 小分子的关卡 3「从 run-ledger 开始一块一个 change」是用户点过头的，留着没动。（同日订正：我先把出处写成 D223、并说它
  与「一张卡 = 一个看得见的结果」方向相反，两处都不对——出处是 D222；读了原条目，它是 11-09 分块落地的排期，一块一张卡
  比后来的实际做法还粗。教训：引用人定的条目之前先读原条目，不照规则文件里的转述下判断。）
- 没有删任何项目自加的规则句：两个项目的 CLAUDE.md 里没有「每个 change 至少一个 reviewer」一类工具包旧句，带决定编号的
  关卡都是人定的。
- 其余四个项目（finance_tool v7.0；zd-tool、sports、energy v5.5）没动，下次开会话时 Session Start 会因版本不等先迁移。

**没做的**
- 旁路试验「spec 里的场景只活在测试里」：要在项目里选一个能力做，属于动项目。
- push：工具包与两个项目的提交都只在本地。

**观察**（不再写等人回填的文字）：部署后两个项目各跑两个里程碑或三周，用同一条命令带 `--baseline` 重跑，对照表追加在
本条目下。方向见上表最后一列；脚本判不了的 RED 事件（小交付仍被立卡、评审超过两轮、AI 自定的线卡住内容而没当场说、
越过人要定的事自己往下做、交接里把没敲定的写成决定）由里程碑汇总自报、人抽查。

## 2026-10-15 — v7.0 change 形态脱离 OpenSpec：spec-in-place + 单文件 change（用户方向，major）

**用户方向（原话）**：「主 spec 是真的契约记忆，这是值得守住的部分；openspec 的四步仪式文件，目前确实也只能证明『写下契约让 fresh-context
critic 能打』有价值，但证明不了四个文件比一页说明简洁清晰的纸或者流程编排图更好，我认为绝非当前时代的最优解了。应该像跳出 superpowers 那样，
思考脱离 openspec 的限制，设计我们自己 skill 的形态最优解。」四答：① 现在切，同时解除同日上午的分批裁定，其余四项目从 v5.5 累计一次迁到
v7.0；② 全局 OpenSpec CLI 整体卸载；③ 接受主 spec 在途期写的是意图（并行需每 change 一个 worktree，进拍定 8 的前提）；④ finance_tool 醒来时累计迁。

**RED**：`docs/evidence/2026-10-14-workflow-review/2026-10-15-v7-change-form-proposal.md`（3 份独立设计 → 合成 → 2 个反方 → 修订，含读数与并排表）。
关键读数（new_review_create 09-15 → 10-15）：主 spec 月读 ≈230 次里 163 次 grep / sed 按 Requirement 名 / Decision ID 定位、40 次 CLI、12 次 Read——
查表式读取，不依赖 OpenSpec；`openspec validate <change>` 月 202 次，配对出的 11 次失败全是「MODIFIED 块漏抄旧 scenario」（delta 机制自造的风险）；
archive 月 49 次调用、配对 26 次 OK、0 次拦截，Architectural Decisions 的 316 条 Source 一直手写（CLI 0 处实现）；7 个生成 skill 5 个零调用，
propose / apply 含 29 处「ask the user / wait」与船长模型冲突，每 R2 载入 32.9KB；delta 累计 1,145KB ≈ 主 spec 全量 1,158KB；design.md 决策进 AD
的比例全时段 75%、近 5 个 R2 49%；在途期就地改主 spec 的先例 ≈9 commit（5 个 ≤7 行外科式，0 丢 scenario）。

**反方接受的修订（7 条 blocking 全部接受）**：Source 只写一次、不设 (in flight) / (archived) 两态（新形态自造的风险不设新仪式）；change.md
加可选 Decisions 段（design.md 里约半数未进 AD 的备选 / 为什么不选有家）；并行前提写明 worktree-per-change（同分支就地改是静默覆盖，原稿写反）；
gate 与 critic 读同一条 spec diff（删 scenario 的 `-` 行要有人看）；diff 基线 = 加入 change.md 的 commit 的父（近 10 个 R2 都单 commit，原写法
critic 对空 diff 打）；三种目录形态如实并存（既有 `openspec/`、新 `docs/`、小项目根 SPEC.md）；其余四项目从 v5.5 累计迁。

**修复（v7.0）**

| 文件 | 改动 |
|---|---|
| `skills/change-loop/SKILL.md` | §1 产物 = 一个 change.md（三种目录形态；头部 `BASE:` 行 = 路由时 HEAD，成文即 docs-commit）；§2 能力契约就地改（Source 只写一次、Superseded、`git diff <BASE>` 范围限定清单文件、并行前提、小项目省略规则）；Spec 自检输入 = change 文件 + spec diff；§4 gate 读同一条 spec diff；§5 Close 五步一个 commit（核 Source / Purpose、`git mv` 后 `git add` 归档目录 + `test ! -d`、BLOCKED 不归档、WITHDRAWN 先核 `git log <BASE>..` 再 `git apply -R`、可选 grep lint、复原 `git diff <BASE>..<archive commit>`）；§6 恢复与等待期按 change 文件；description 去 opsx |
| `skills/change-loop/dispatch-prompt.md` | critic 输入与第 1 / 2 / 4 / 5 / 6 条改措辞；reviewer 变体输入含 spec diff |
| `skills/value-review/SKILL.md` | retros 路径措辞；⑤ 加在途 change 的 Spec 改动一行 |
| `skills/project-bootstrap/SKILL.md` | description 改为 retiring OpenSpec generated files；Step 0 无外部前置；Step 2 中型项目建 docs/specs 与四段骨架；Step 3 hooks 3 个；Step 4 break-check 改跑 Verify 样例；迁移段：分批裁定解除、v5.5→v6.0 ④ 跳过且 ⑤–⑦ 并入累计迁移、新增 v6.1→v7.0 六步（卸载前记 validate 基线、`git rm --ignore-unmatch`、按实际目录写、引用清扫正则一行、小项目做 ①②③⑤）+ 机器级卸载 CLI；Common mistakes 加「不跑 openspec update」 |
| `templates/change.md`（新）/ `templates/CLAUDE.md` / `templates/openspec-config.yaml`（删） | change 模板；Session Start 两句、Enforcement 行三 hook；config 模板退役 |
| `hooks/warn-route-before-opsx.ps1`（删）、`hooks/README.md` | 清单 / 注册片段 / echo 表同步（4 → 3） |
| `GUIDE.md` | 头注 v7 行；§2 回退格；§3 beads / Spec Kit 行改措辞 + 加 OpenSpec 退役行；§4 排查去 openspec、config 法则改为遗留注；§5 接口表（change 文件、能力主 spec、hooks 3、删 config.yaml 行）+ v6.1→v7.0 对照表 + 历史迁移段注；§6 热存储含在途改过的主 spec 段、能力契约行、归档 change.md、AD 行、retros 措辞 |
| `README.md`、`VERSION`、`docs/specs/2026-10-15-v7-change-form-design.md` | v7.0 |

**Ablation 台账**（切除 → 守护的失败 → 复发信号 → 回装方式）

| 切除项 | 守护的失败模式 | 复发信号 | 回装方式 |
|---|---|---|---|
| 四件套拆分（proposal / design / specs delta / tasks） | 意图、决策、契约、计划分家后各自可审 | critic blocking 真缺陷占比明显低于基线约半数；或 change.md 连续 >40KB | 回装 design 段为独立文件 |
| delta 文件 + `openspec validate <change>` | MODIFIED 整块重写丢 scenario | 某 R2 Close 前后 `grep -c '#### Scenario'` 减少且无 REMOVED 说明 | 回装 Close 前的 scenario 计数检查（一行），不回装 delta |
| `openspec archive -y` 合并 + `list` 无 active 仪式 | 归档漏合、在途遗忘 | 主 spec 与归档 change.md「Spec 改动」对不上；`ls <changes dir>/*/change.md` 长期非空无人提 | 回装 Close ② 的核对清单扩成脚本 |
| config.yaml rules / guidance 注入 | agent 忘写 Loop Contract | change.md 缺 Loop Contract 进了 Close | 模板已承载；回装 = Session Start 一句核查 |
| hook warn-route-before-opsx | 不路由直接开 change | change.md 头部无 Route 行 | 回装为 Write 匹配 change.md 的 hook |
| OpenSpec CLI（机器级） | spec 结构漂移 | `grep -L '#### Scenario'` 命中增多；新 spec 缺 Purpose | 回装一行 grep 进 Close ⑤（已是可选），不回装 CLI |

**v6.0 GREEN × v7.0 影响**（v6.0 条 7 条观察自 2026-10-15 与 v7 同期）

| v6.0 GREEN | 影响 |
|---|---|
| 1 首份汇总 ≤40 行无代号有反应；2 ⑥ ≤1 条；3 首次反方；4 到期审；5 等待期不越界 | 不受影响，照常归因 |
| 6 迁移后 CLAUDE.md 字节与 Hard Rules 条数、decisions 增速 | 受影响：v7 迁移再改 CLAUDE.md 三行，基线以 v7 迁移 commit 后为准 |
| 7 ablation 复发信号里「tasks.md 连续 ≥3 次局部补丁」「openspec-config 行」 | 失去对象：改为 change.md Tasks 段；openspec-config 行作废 |

**GREEN 观察位（到期 2026-11-30 或注明次数）**：首个 v7 R2 的 change.md 字节（>40KB = RED）与 Decisions 段使用（★ 进 AD 几条）；
critic blocking 真缺陷占比（基线约半数）——2 个 R2；每个 R2 Close 前后 `grep -c '#### Scenario'`——2 个 R2；并行前提是否被触犯——首次并行；
首个新项目立项时 `docs/specs/` 格式只靠 reviewer 守住——1 次立项；归档后用复原配方真能圈出本 change 的契约改动——1 次。

**验证补记（2026-10-15，评审、部署、迁移、卸载后）**
- fresh-context 评审 2 视角（一致性与裁定保真 / 可执行性与迁移，只读，约 37 万 token、13 分钟）：25 条意见、5 条 blocking，归为两件事——
  ① diff 基线「加入 change.md 的 commit 的父」在 change 文件未提交时无定义（scratch 实测 `git diff ^` 报 bad revision），SPLIT 子 change 也取错，
  归档后 `--follow` 在 Close 段把文件撑大时会断（相似度 <50% 判成 D+A）→ 统一改为路由时在 change.md 头部记 `BASE: <当时 HEAD>`，critic / gate /
  WITHDRAWN / 归档复原全读这一行，SPLIT 子 change 抄父的，change 文件成文即 docs-commit；② 模板与 skill 把接口行写成 `Decided（可选）:`，
  `grep 'Decided:'` 抓不到 → key 保持字面，「可选」进占位符。minor 全部接受：Close ③ `git mv` 后 `git add` 归档目录（否则 Close 段留在脏树）；
  BLOCKED 不归档（留在 changes dir 就是在途标记）；WITHDRAWN 先核 `git log <BASE>..` 只有本 change 的 commit；`git rm -r --ignore-unmatch`
  （finance_tool 无 schemas 目录）；卸载前记 validate 基线写进迁移段；bootstrap ② 按实际目录写、通用化 proposal 措辞、清扫正则放一行、
  小项目做 ①②③⑤；value-review / dispatch-prompt 两处「proposal 的 Why」→「change 文件的 Why」；hooks/README「apply 阶段」→「内环」；
  GUIDE 标题与接口表头 v7、`Gate:` 两处说明、§4 永不 update 不限版本、§5 v5.1→v5.2 段标作废；模板「Spec 改动」一行一条、★ = 路由时已写进
  AD、`## Close` 标题纯净、小项目省略规则；接口只锁三段名 + Decided 行。
- 验证：hooks/README 注册片段解析为 3 条命令；skills / templates / hooks 对 opsx / openspec / proposal / spec-lite / `.openspec.yaml` /
  `schema: lite` / SHALL / route-before / `$BASE` / `--follow` 的命中只剩既有项目目录名两处与 hooks/README 退役注一处；templates/change.md
  段名与 change-loop §2–§5 引用一一对应；尺寸 change-loop 11,546（契约 ≤11.5KB 边上，吸收了原 opsx 每 R2 32.9KB 的加载）、dispatch 5,780、
  value-review 6,999、bootstrap 11,900、change.md 2,267、模板 CLAUDE.md 2,595。
- 部署：三 skill `diff -rq` identical；标记 v7.0。
- new_review_create 迁移 commit `0f329f4`（用户 10-15 认了）：`git rm` 7 个 openspec-* skill、7 个 opsx command、schemas/lite 3 文件、
  config.yaml、route hook 脚本；settings.json 只剩 destructive-git / backlog-size；CLAUDE.md Session Start（`openspec/changes/*/change.md`
  或根 SPEC.md）、Stack 归属行（归档 change.md，旧归档为 proposal.md / spec-lite.md）、Enforcement 行、Toolkit 行 v7.0；backlog Now 加待确认；
  `docs/notes/2026-10-15-openspec-validate-baseline.md` 记基线 24 passed, 0 failed；引用清扫：CLAUDE.md / backlog 无前瞻性命中，
  watchlist / decisions 5 处均为历史，项目 skill 零命中。
- 机器级：`npm uninstall -g @fission-ai/openspec` → removed 80 packages；`openspec` 命令已不存在。
- 其余四项目（finance_tool / zd-tool / sports / energy）仍为 v5.5，Session Start 比对不等时按 bootstrap 累计迁移段一次迁到 v7.0。

## 2026-10-15 — v6.1 superpowers 退役、两个守卫 hook 退役、「随时可说主线错了」（用户裁定，minor）

**用户裁定（2026-10-15 第二轮，针对根子 C「锁死的天才」）**：① superpowers 可以卸载——「superpowers 的能力我现在只用 brainstorming 这一个，
顶尖模型不需要一个 skill 才会开会讨论」，半年前的产物；连带挡它的两个 hook 退役。② v6.0 只允许 AI 在汇总里提「主线错了」是工具包自己造的
新锁，释放：任何时候当场一行说出来，不必等回顾；「不要给自己设计新锁」。③ 第三把锁的方向：主 spec 是契约记忆要守住；OpenSpec 四件套
「目前确实也只能证明写下契约让 fresh-context critic 能打有价值，但证明不了四个文件比一页说明简洁清晰的纸或者流程编排图更好」，
「绝非当前时代的最优解」；要像跳出 superpowers 那样思考跳出 OpenSpec 的形态限制，设计自己的 change 形态——进入设计，另起条目。
用户同时确认「少仪式、少既定前提，留契约和红线」对 Opus 5.5 同样成立。

**RED**：superpowers 的 SessionStart 注入 using-superpowers（「只要有 1% 可能就必须调用」「你没有选择」「这些念头都是在找借口」），
正是《Prompting Claude Fable 5》点名会压低输出的 prescriptive 写法；用户全局 CLAUDE.md 已花五行让渡其 gate；工具包用两个 Tier 1 hook
挡它的两个 skill；v6.0 已把 brainstorm 收窄到立项与方向态、切除 TDD 顺序——插件剩余价值接近零，成本是每个 session 先戴一副「服从」的眼镜。

**修复（v6.1）**：`hooks/` 删 `block-replaced-skills.ps1`、`block-superpowers-specs-dir.ps1`，README 清单 / 注册片段 / echo 表同步（6 → 4）；
`templates/CLAUDE.md` Enforcement 行去「block 类」；bootstrap Step 0 去 superpowers 前置、Step 1「REQUIRED SUB-SKILL: superpowers:brainstorming」
改为「立项 brainstorm 是一场对话，只问属于人的题，打包一次问完」、Step 3 清单 4 个、迁移段加 v6.0 → v6.1（注销两个 hook、删脚本、Toolkit 行 v6.1）；
change-loop §1 与 value-review 共同规则各加一句「任何时候觉得当前步在白做或主线错了，当场一行说出来，不必等回顾」；GUIDE §3 加 superpowers
退役行、§5 hooks 接口行注明例外（清单只减、旧注册无害，按 minor）、v6.0 → v6.1 一段；README 版本表；VERSION v6.1。机器级：卸载 superpowers 插件。

**Ablation 台账**

| 切除项 | 守护的失败模式 | 复发信号 | 回装方式 |
|---|---|---|---|
| hook block-replaced-skills | writing-plans / executing-plans 抢走路由与内环 | 插件被重装且这两个 skill 被调用 | 回装 hook |
| hook block-superpowers-specs-dir | brainstorming 把 spec 写进 docs/superpowers/specs/ | 同上 | 回装 hook |
| 立项依赖 superpowers:brainstorming | 自由采访漏问要素 | 新项目立项的 North Star 三要素缺项或主线路径写不出 | 回装 skill 依赖（或写进 bootstrap 一张问题清单） |

**验证与 GREEN 观察（到期 2026-11-30）**：见本条目末「验证补记」。GREEN：下一个新项目立项是否一次写齐 North Star 三要素与主线路径；
任何 session 再调用 superpowers:*（应为 0）；AI 在两次汇总之间有没有当场提过「主线错了」（有即说明锁确实松了，内容进汇总 ④）。

**验证补记（2026-10-15）**
- hooks/README 注册片段按 JSON 解析：4 条命令（warn-route-before-opsx / warn-destructive-git / block-unsafe-test-commands / warn-backlog-size）。
- grep：skills / templates / hooks 对 superpowers、block-replaced、block-superpowers 的引用只剩 bootstrap 两处（前置说明、v6.0 → v6.1 迁移段），
  均为「已退役」语义。
- 尺寸：change-loop 9,346、value-review 6,881、bootstrap 11,671、模板 CLAUDE.md 2,604（较 v6.0 各 +0.1–0.3KB：那一句与迁移段）。
- 部署：`~/.claude/skills` 三目录 `diff -rq` identical；标记文件 v6.1。
- 机器级：`claude plugin uninstall superpowers@claude-plugins-official` → 「Successfully uninstalled plugin: superpowers (scope: user)」，
  `claude plugin list` 不再出现（实际装的是 claude-plugins-official 源的 6.3.0，不是旧 bootstrap 文字写的 obra marketplace）。
  本会话已注入的 using-superpowers 文本到会话结束才消失。
- new_review_create：settings.json 注销两个 hook（剩 route / destructive-git / backlog-size 三条），删两个脚本，Toolkit 行 v6.1，commit `38cbd51`（未 push）。
- 顺带：用户全局 CLAUDE.md 仍有五行让渡 superpowers gate 的文字，现在指向已卸载的插件；是否删由用户定——其中「R0 直接做」
  「就在当前分支做」「要问就打包一次问完」是独立偏好，仍有效。

## 2026-10-15 — v6.0 船长模型：人机分工翻转、里程碑汇总、方向反方、热存储到期、过程约束减法（major）

**RED**：下方 2026-10-14 条及其完整记录 `docs/evidence/2026-10-14-workflow-review/README.md`（四个根子、八条拍定、撤回表）。
设计过程与反方并排：同目录 `2026-10-15-v6-proposal-adversary-panel.md`——工具包会话先写 30 条草案，再起 6 个 fresh-context
agent（3 个独立设计视角：减法优先 / 契约记忆优先 / 船长模型优先；3 个反方：重流程修重流程 / 证据保真 / 可执行性与迁移），
52 条反对、15 条 blocking 全部接受进修订（三组设计者在 9 个要点上独立收敛；三个反方都撞到同一处：被删规则还活在模板
CLAUDE.md 与 openspec-config 里）。设计契约：`docs/specs/2026-10-15-v6-captain-model-design.md`。

**用户裁定（2026-10-15，四条，在 10-14 八条之上）**：① 触点收缩认——开工前只剩立项 brainstorm（只确认 North Star 与主线）与
方向态 change 先定方向，R2 spec 人批准与每 change brainstorm 取消（改 09-27「spec 经人批准」）；② 「最不满意」一问移到里程碑
汇总末行必填，判决先写（改 09-11「route check 第一行固定问人」）；③ 热存储选 A：沿用 10-14 定义（watchlist / decisions 属热），
decisions 只收方向 / 钱 / 时间 / 找谁，watch 优先写到会被读到的地方，到期 AI 审后删行并在汇总列出；④ 先迁 new_review_create
跑一个里程碑看 GREEN，再迁其余四个。

**修复（v6.0）**

| 文件 | 改动 |
|---|---|
| `skills/change-loop/SKILL.md` | 问人四类 + `Decided:` 可选行；R2 不等人批；R3 = 方向态先派反方；路由两行（删 Next）；R1 = 单文件含 Loop Contract（lite schema 正式化）；spec 只写契约；切除一 task 一迭代 / 5 次上限 / stuck 三判据（留一句）/ TDD 顺序 / 每 change 默认先 brainstorm / 「计划脱节重生成 tasks」/ 三分类 / Errata 仪式 / 两处过期槽 / 「假设靠读取验证」/ 「harness 警告时收工」/ 合理化反驳句 / R0 数值；常设授权段压缩为两行；Close 删 `主线:` 复述与工具名；等待期一段；路由时按路径 grep watch |
| `skills/change-loop/dispatch-prompt.md` | reviewer 冲突由 AI 裁定记 `Decided:`；单 reviewer 核 Verify 覆盖 Outcome 与 scenarios；新增「方向反方变体」（快照 + 改名 + `claude -p` 只读配方、并排表四列、Agent 退路标弱一档）吸收 R3 skeptic |
| `skills/value-review/SKILL.md` | route check 六项 → 里程碑汇总七段（写给人、无代号、②③ 由命令生成、⑤ 机械信号 a / b 必写、⑦ `工具包:` 行、末行「最不满意」）；project review 第 5–7 项由方向反方写并排；触发加大投入前 / 机械信号，删支线计数 ≥3 与 8 周 / 钻牛角尖连击；删观察位表；description 同步 |
| `skills/project-bootstrap/SKILL.md` | 人只确认 North Star 与主线；brainstorm 产出加项目参数；v3→v5.4 迁移段移到 GUIDE §5；新增 v5.5→v6.0 七步 + 分批裁定（到期 = new_review_create 首份 v6 汇总）；Common mistakes 加「向人问技术题」 |
| `templates/CLAUDE.md` | North Star 删三分类两行；Stack 加项目参数行；Hard Rules 9→7（测试条改写、删外部库验证、语义模糊 → 问人四类、subagent 两条合一含方向反方） |
| `templates/backlog.md` | Now 三字段（删支线计数）；下一步示例含等待期活；支线段写到期规则与就地放置优先；头部「超了先审再移出」 |
| `templates/openspec-config.yaml` | rules / guidance 每项双引号字符串（修 09-15 被 OpenSpec 忽略的根因：未加引号的「冒号 + 空格」被 YAML 解析成映射）；删「每迭代恰好一个 task」与 Errata 句；Decisions 句改中性措辞 |
| `hooks/warn-route-before-opsx.ps1` | 文案 Route / mainline lines（脚本名、matcher 不变） |
| `GUIDE.md` | §1 加契约 vs 流程边界、人机分工、四问、四条工程原则；§2 速查；§3 加并行 / 双反方两行；§4 加 config.yaml 字符串法则；§5 接口表 v6.0 + v5.5→v6.0 对照表 + 历史迁移步骤附录；§6 归属表热 / 冷、decisions 语义、`Decided:`、冻结能力移冷、`工具包:` 行 |
| `README.md`、`VERSION` | v6.0；修改约定加三条（skill 不放观察位；改 skill 前先读各项目 `工具包:` 行；加约束先答四问） |

**Ablation 台账**（切除 → 守护的失败 → 复发信号 → 回装方式；复发时记一行含当时模型，只定点回装）

| 切除项 | 守护的失败模式 | 复发信号 | 回装方式 |
|---|---|---|---|
| 每迭代恰好一个 task | 一次做太多、提交粒度失控 | 单 commit 混多个 task 且 gate 抓到跨 task 回归 | 回装一句 |
| 5 次迭代上限 + stuck 三判据（空 diff / 同签名 2 次 / 往返一圈） | 无效重试 | 同一错误签名重复 ≥3 次仍在改（失败注记可数） | 回装三判据 |
| 先写失败测试的顺序 | 无测试实现、假绿 | gate C 类「验证太弱」占比升过 7%（基线 20/307） | 回装顺序 |
| 每 change 默认先 brainstorm（superpowers:brainstorming） | 未审视意图直奔 spec | R2 change 做完被整体撤回且起因是意图误读（汇总 ② 被否决） | 该项目 CLAUDE.md 恢复每 change brainstorm |
| 「计划与现实脱节 → 从 spec 重生成剩余 tasks」 | 逐行补丁式修计划 | tasks.md 连续 ≥3 次局部补丁后仍与 spec 脱节 | 回装一句 |
| Outcome 三分类 + enabling ≤2 change | 技术自嗨、enabling 永不落地 | 汇总 ① 连续一个里程碑为空；反方指出连续 ≥3 个 change 无用户可见产物 | 回装三分类列 |
| 「语义模糊停下问」/ R2 spec 人批准 / [decide] A/B 停等 | 大规模做错东西无人看 | 汇总 ② 里用户否决了一条事前批准本可拦住且难撤回的决定 | 该项目 CLAUDE.md 恢复 R2 事前批准 |
| 支线计数 + 主线段只经回顾批准增删 | 支线连击无人回顾（钻牛角尖） | 用户再说「钻牛角尖」而机械信号未亮；AI 的主线改动被用户否决 ≥2 次 / 里程碑 | 回装计数或审批门 |
| 「最不满意」首问在第一步 | 失去人的信号通道 | 用户在汇总之外主动提出方向 / 流程问题 ≥1 次 / 里程碑 | 问句提回显眼处 |
| 观察位 #4–#6、两处评估 / 观察位 | 回顾系统性盲点 | 出现 #5 / #6 本会标出的方向问题而机械信号未触发反方 | 加一条机械信号 |
| Errata / Decisions Source-Superseded 仪式名（留一句分流） | 订正回流 backlog；架构失忆 | 订正进了 backlog / decisions；AI 重提已 Superseded 方案 | 回装一句 |
| 「『这次简单』不算」反驳句 | 借口式免跑 gate（09-02 zd-tool） | `Gate:` 行免跑理由出现「简单 / 小 / 明显」而无具体信号 | 定点回装 |
| §1「假设靠读取验证不靠回忆」；§6「harness 警告上下文时收工」 | 凭记忆改码；上下文过载 | 对既有代码的错误假设进 gate [blocking]；后者 harness 已自动摘要，无复发形态 | 回装一句 |
| R0 ≤1 小时 / 一次 commit | 大活伪装 R0 绕 gate | R0 commit 被回归修复指回且本应由 gate 抓 | 回装数值 |
| 路由 `Next:` 行、Close `主线:` 复述、工具名点名 | 下一步脱节；静默跳过验证环节 | 路由后实际动作与声明不符；Verify 工件与 spec 对不上在 archive 后才发现 | 回装行 |
| Hard Rules「外部库先验证」「测试承重墙：不删除」 | 幻觉 API；为变绿删测试 | 外部库不存在的缺陷进 gate；删测试换绿被 reviewer 抓到 | 回装一句 |
| openspec-config「每迭代恰好一个 task」、Errata 句 | 同上 | 同上 | 同上 |

**验证（2026-10-15）**
- 尺寸（wc -c，改前 → 改后，评审消歧补句后的终值）：change-loop 11,053 → 9,249（−16%；设计值 ≤7.5KB 未达，判定不再删语义，
  契约改为 ≤9.5KB）；dispatch-prompt 3,377 → 5,346（+方向反方变体，仅派发时读）；value-review 7,170 → 6,804；project-bootstrap
  14,408 → 11,390（历史迁移段移到 GUIDE §5）；模板 CLAUDE.md 2,392 → 2,615（+项目参数行，Hard Rules 7 条）；backlog 1,703 → 2,028。
  每 change 必读（change-loop + 模板 CLAUDE.md + backlog）15.1KB → 13.9KB——提示层字节只减了 8%，真正的减法在条目数（Hard Rules 9→7、
  路由 3→2 行、Now 4→3 字段、切除十余处过程约束）与项目侧热存储（decisions 只收四类、watch 到期）。
- 陈旧锚点 grep（`Next:`、`支线计数`、`评估位`、`观察位`、`三分类`、`每迭代恰好`、`harness 警告`、`承重墙`、`语义模糊`、`Errata`、
  `回报一次后`、`靠读取验证`）在 change-loop / value-review / templates / hooks 零命中；bootstrap 只在 v5.5→v6.0 迁移段作为「要删的旧句」出现。
- `templates/openspec-config.yaml` PyYAML 6.0.3 解析：rules.tasks 2、apply 2、archive 3，每项均为 str。
- `warn-route-before-opsx` echo 用例（独立隐藏控制台、chcp 936、无 BOM UTF-8 含中文 cwd）：`opsx:propose` → 一行 JSON
  `additionalContext`「…(Route / mainline lines)…」exit 0；`opsx:proposed` / `change-loop` → 静默 exit 0；坏 JSON → stderr exit 1。
- fresh-context 评审与部署副本 diff：见本条目末「验证补记」。

**收口旧观察位**
- 09-27 GREEN「免跑一侧会不会漏问题」→ 关闭：09-29→10-13 10 个 change，critic 12 轮 / gate 13 轮 / 增量 18 轮，写完代码后的 gate 87% 真缺陷，
  未发现可归因于免跑轮的漏网（`docs/evidence/2026-10-14-workflow-review/raw/gate-findings-0929-1013.md`，本机）。
- 09-22「Loop Contract 要必不缺应进模板或 hook」→ v6 以「R1 单文件 = Loop Contract」处置，不加 hook（无契约缺失的 RED）。
- 09-23「non-blocking 守卫自检路径（v5.6 候选）」→ 延后；触发 = 下次改 hook 脚本，或再出现守卫静默失效。
- 09-15「config.yaml archive guidance 被 OpenSpec 整体忽略」→ 根因与修法见上表 openspec-config 行。
- change-loop 两处「回报一次后删除」槽位（09-12 / 09-14 / 09-22 已回报）已删；value-review 观察位表已删；今后 skill 正文不放观察位。

**GREEN 观察位**（到期 2026-11-30 或注明次数；到期未回填即作废，不再承载在 skill 里）
1. new_review_create 首份里程碑汇总：≤40 行、无内部代号、用户有反应（答了末行或否决了 ② 任一条）——2 个里程碑。
2. 汇总 ⑥ 需要人定的问题每里程碑 ≤1 条——2 个里程碑。
3. 首次方向反方实战：并排表行数、接受 / 否决条数、反方方向建议与最终决定是否相反（回测预期相反）——1 次实战。
4. 到期审：移出条数 vs 用户否决条数；真跑暴露的缺陷其条件曾在被移出条目里 = RED——2 个里程碑。
5. 等待期产物是否碰到隔离区外路径——1 个等待期。
6. 迁移后 new_review_create CLAUDE.md 字节与 Hard Rules 条数；decisions.md 增速。
7. Ablation 复发信号逐条核一次——2026-12-31。

**待琢磨（留档，拍定 8）**：多 change 并行。冲突类型（多线程类比）：同一批源文件（合并冲突，看得见）；函数行为或契约（数据竞争，不崩溃
但结果错——串行时已发生：广度门改按段计，交付包仍按标注计）；热文档（Now 整段覆盖、主 spec 归档合并的非原子读改写）；运行时数据
（runs/、ChromaDB、SQLite 读到写了一半的状态）；测量基准被中途改动；长进程无锁重入；「只在绿提交」互相阻塞。候选手段（未定）：
worktree 只隔离代码、数据目录与热文档也要分；声明读写集合有交集即串行；测量读带哈希的不可变快照；合入设串行点逐个 rebase + 全量
Verify；热文档每 change 各写各的、里程碑再合。风险：这套机制本身就是不小的工程。首次实战时机与第二反方开不开，等 new_review_create 迁移时用户定。

**标定集**：方向反方的参考标定 = new_review_create 09-19（`9080f72`）/ 09-23（`cfe3a70`）两个快照 + 预登记与盲评
（`docs/evidence/2026-10-14-workflow-review/raw/backtest/`，本机）；换模型或改反方提示词时重跑一次作参考——只有一个已知转向，不作判据。

**验证补记（2026-10-15，评审与部署后）**
- fresh-context 评审 3 视角（一致性 / 裁定保真 / 可执行性，只读，约 69 万 token、14 分钟）：32 条意见、3 条 blocking，全部接受——
  ① change-loop 把 R3（含 ARCHITECTURE / 数据契约）无条件接到「先派反方」，与 value-review 触发表矛盾（三方均提）→ R3 拆为「方向项交人定、
  反方按 value-review 触发表」，ARCHITECTURE / 数据契约归 R2，不派反方不问人；② `schema: lite` 不是 OpenSpec 内建、缺一次性命令
  `openspec schema init lite --artifacts "specs,tasks" --no-default`（本机实测 finance_tool 无 schemas/）→ bootstrap Step 2 与迁移 ④ 补上；
  ③ 到期「两次汇总」没定义怎么数（按旧 route-check 算，首份 v6 汇总会一次到期约 85 条）→ 只数 `*-milestone.md` / `*-project-review.md`，
  ②③ 超 5 条时正文留前 5 条 + 计数、全文作附录。minor 全部接受：模板项目参数示例去 Codex 与数字；第二反方参数三值与派发规则对齐；
  机械信号 a 固定写法「✓ / ✗（连续第 n 次）」；② 命令写成可粘贴形式并覆盖 docs/notes；等待期产物写 `docs/notes/<date>-waiting.md`、Now 只改一句；
  gate 段补「免跑理由指出具体信号」；到期审加「改绑」出口；bootstrap 迁移补 Session Start 删句、其余项目参数写「无」、文件不存在不建、
  context 只删同义句、分批裁定退出路径；GUIDE §5 历史表被误改的两行恢复、§2 回退格；hooks/README「不做 hook」段更新；README 三问→四问；
  ablation 台账补 brainstorm 与重生成 tasks 两行；FIELD-LOG 头部与标定集一行。未改：`block-replaced-skills.ps1` 提示语里的「SPEC-lite」
  保留为别名（文件名 spec-lite.md 仍成立）；openspec-config context 的「全量测试需人批准」保留为机器安全红线。
- 部署：`~/.claude/skills/{change-loop,project-bootstrap,value-review}` 覆盖复制，`diff -rq` 三目录 identical；
  `~/.claude/my-work-skill.toolkit-version` = `v6.0`（无 BOM，字节 76 36 2E 30）。
- new_review_create 迁移（分批第一批，无人值守先提交后确认）：CLAUDE.md Hard Rules 10 → 7（删 watch 触发标签规则、语义模糊停下问、
  外部库先验证、测试承重墙旧句）；North Star 删三分类行；Session Start 删「只在 gate 或阻塞时问」；Stack 加项目参数行（初值取自 decisions 10-07，
  待确认）并收入一条原在 backlog Now 的运行须知；backlog Now 删支线计数、悬而未决加迁移待确认；decisions.md 头部加「只收四类」行；
  openspec/config.yaml rules / operations 对照模板替换，context 不动；lite schema 已存在跳过；route hook 重部署，echo 用例 opsx:propose →
  一行 JSON、opsx:proposed → 静默、坏 JSON → exit 1；Toolkit 行 v6.0。其余四个项目按分批裁定待第一批首份汇总后再迁。

**方法注**：面板 6 个 agent 均 fresh-context 只读，约 101 万 token、18 分钟；反方自标的两处推测已由本会话 harness 说明核实
（subagent 会被注入与主会话相同的 CLAUDE.md，所以 Agent 派发的反方独立性确实弱一档；harness 系统提示不含「外部库先验证」）。

## 2026-10-14 — new_review_create 工作流回顾：流程过重、人机分工放反、约束还在防旧失败（v5.5，RED，未改 skill）

用户在等专家回信的空档主动发起，只讨论不改。**完整记录（必读）**：`docs/evidence/2026-10-14-workflow-review/README.md`——
含讨论过程、用户原话、证据、撤回的假设、拍定 / 未定 / 待琢磨三态。原始数据在同目录 `raw/`（本机留存，已 gitignore：仓库公开，数据含项目内部细节）。

**用户原话（摘）**：「流程开销占比高，而且大多数都在写文档和改测试……有一种10分努力，7分在刀把刀背的感觉」；
「很多watch或者decision之后就忘了，你忘了，我也忘了」；「问的内容有很多我自己也不知道应该怎么定，大多数时候我都是直接选你建议的那项」；
「人是船长……AI甚至可以充当临时反方来辩论式的确认决策」；「就像是一个被锁住的绝世天才」；「在此之前，你从来没有质疑过现在是否有问题」；
「我坚决不希望这些设计过时陈旧且繁重的约束将现有强大模型能力给限制在一个框中」。

**RED 证据（new_review_create，09-24→10-14，448 commit / 20 个归档 change）**：

| 根子 | 读数 |
|---|---|
| A 写进去有机制，读回来、清掉靠记忆 | watchlist 106 条只关 13；同一件事（额度线）问 11 次；6 条早定被推翻链；AI 每月读 watchlist / decisions / backlog / 主 spec 各约 220–260 次，条目照样悬空（读了不行动）；本工具包 09-28 后零回填、两个「回报一次后删除」的观察位已回报仍在 |
| B 人和 AI 分工放反 | 62 条裁定里 40 条用户判不了（技术 / 领域题），其中 33 条选推荐；用户改推荐几乎只在钱和时间上；value-review 第一步就问人「最不满意」，方向问题全由用户发现 |
| C 约束还在防旧失败 | v5 只减了工具包提示词，项目约束文档长到约 1.4MB（主 spec 1.16MB）；55% commit 只动流程文件；测试是产品代码 1.5 倍，约一半守冻结代码；这些流程没拦住真实发生的跑偏（run 目录 2.15 万行专用脚本） |
| D 单链串行 | 用户要多个功能同时推进；并发冲突复杂（多线程类比），未定 |

**撤回**：「gate 是刀背」——307 条 critic / gate blocking 里 70% 是真缺陷（09-29 起写完代码后的 gate 87%），gate 保留；「估算偏差」——是用户休假。
**回测**（预登记 + 盲评）：09-19 快照上，同模型（Fable 5.1）不加载工作流的外部反方对 09-24 重构四个核心点得 8/8，当时工作流内回顾 2/8；
09-23 快照（Opus 5）外部反方 3 / 2 分、工作流内 4 分，且方向建议相反。⇒ 外部反方擅长发现问题，方向建议不能直接采用。

**用户拍定（2026-10-14）**：
1. 判不了的技术题全部交给 AI；只问钱、时间、方向、找谁；常设偏好定一次。
2. 只在里程碑给用户一份汇总。
3. 热存储有上限、冷存储随便长；条目到期 AI 先逐条审再移出，汇总里列出。
4. 大幅精简流程：约束结果和红线，不约束过程；守住契约记忆。
5. 方向层反方：大投入前 + 机械信号触发；反方要点与 AI 反驳并排书面给用户。
6. 资源限制（Codex 额度、API 预算）是项目参数，不是工作流常量。
7. 等待期 AI 自主做只读或只写隔离区的活，汇总里报。
8. 多 change 并行要做，设计不急着定。

**未定（AI 提议，见完整记录 §6）**：热存储机制细节、反方具体形态、契约与流程的边界、项目层消融、测试与 spec 精简、观察位自带到期日、三条工具包原则候选（skill 不写数据逻辑；不用正则审自由文本做隔离；不自定契约）。
**提醒**：别用新的重流程修旧的重流程；本轮方向大概率动 GUIDE §5 的接口（major + 迁移段）。

## 2026-09-27 — critic / gate 按路由固定必跑，用户嫌机械（v5.5，RED，未改 skill）

new_review_create 板块 5 第 2 步里程碑后的 route check，第一问「最不满意」的回答。
**用户原话**：「2和3吧，感觉目前的流程和gate比较机械化，就是无论内容都默认必走critic/gate，这里的执行我认为可能更需智能一些，比如模型直接帮我判断是否需要走」

**本期读数（09-24→09-27，6 个 change，R1 ×4 / R3 ×2）**——每次 critic / reviewer 都返回了 blocking：

| change | 路由 | spec critic | gate reviewer |
|---|---|---|---|
| support-verification-spike | R1 | 1 个：6 blocking + 8 nit | 1 个：4 blocking + 11 nit |
| judge-calibration-spike | R1 | 1 个：5 + 9 | 1 个：3 + 7 |
| n2-fixlist-judging | R1 | 1 个：4 + 8 | 1 个：1 + 7 |
| n2-edited-fix | R1 | 1 个：B1–B7 | 1 个：5 + 8 |
| verify-docx | R3 | 3 视角 | 3 视角，blocking 全修 |
| verify-judge | R3 | 3 视角 | 10.2 三视角 7 / 10 / 11+2；10.3 增量两视角 0 / 1 |

**张力**：读数不支持「gate 空转」——几乎每次都有 blocking；但用户的抱怨是**规则不看内容**：R1 必派 1 critic + 1 reviewer、R3 必派 3+3，
增量 gate 也照跑，模型没有「这次不值得」的出口。先例同形：2026-07-09 用户把 Verify / Polish 从必走改为判断项
（「change-loop 的 skill 我们不能再做加法……合理的做减法」）；反向先例：2026-09-02 zd-tool 模型自行 inline 替代 gate，才立了「没跑 = DONE-ungated」。
尚未核的：这些 blocking 里有多少是「文档对自己描述错了」一类自指问题（09-23 H.1 的 10 条 blocking 全是这类），多少是真实缺陷——改规则前该分一次类。

**用户裁定（09-27，选推荐项「模型判定 + 底线」）→ 修复（减法式，不加新块）**：
- change-loop §2「Spec 自检」与 §4 gate：跑不跑、几个视角按内容判定，契约头部 `Critic:` / `Gate:` 各一行写计划与理由；给出「该跑 / 可免」的具体信号，
  免跑理由必须指出信号，「这次简单」不算（堵 09-02 那类合理化）。
- **底线**：动产品代码（非一次性脚本）、数据契约或 ARCHITECTURE 的 R1+ change 至少一个 fresh-context reviewer；底线没跑才降 DONE-ungated，按判定免跑不降级。
- 增量 gate 默认免，修复引入新逻辑或新数据路径才跑。R2 的「critic 修完经人批准」改为「spec 经人批准」（critic 按判定）。GUIDE 对照表同步。
- 无接口变化（项目 CLAUDE.md 常设授权行不用改），不升版本；已部署到 `~/.claude/skills/change-loop/`。

**GREEN 观察位**：new_review_create 板块 5 第 3 步 `evidence-tools` 是新规则下第一个 change——回报 `Critic:` / `Gate:` 两行的判定与理由、
免跑的环节事后有没有漏出问题（后续 change 或真跑发现本该由 gate 抓的缺陷 = RED）。

**GREEN 观察（new_review_create `corpus-core`，09-27 → 09-28，新规则下第一个 change，R3）**：
- 写下的计划与理由：
  - `Critic: spec critic + 假设对照代码 — 新数据契约、新架构决策；免 skeptic：无预登记 / 盲测口径`；
  - `Gate: spec 合规 + 代码质量 — 动产品代码、数据契约、ARCHITECTURE，落在底线内；增量 gate 默认免，修复引入新逻辑才跑`。
- 实际运行与收获：
  - critic 两视角共 13 blocking。其中三条若漏过会让真跑证据失真：Crossref 字段漏进 verify 报告、打开 Chroma 就会写文件、PowerShell 置空变量等于删除；
  - gate 两视角合并 6 blocking，其中 CLI 在库错误、HTTP 错误、值错误下打印 traceback；
  - 按「修复引入新逻辑」判跑了一轮增量 gate，再抓到 1 条（voyageai 的其他 4xx、PDF 被占用时的 `PermissionError` 仍会打印 traceback）；
  - round 2 只收窄输入和错误边界，判定免第三轮。
- 读数的含义：
  - 按规则判定之后跑的轮次，没有一轮是空转的；
  - 「按内容判定」这次落在了「跑」一侧，因为信号都在：新数据契约、R3、真钱真跑。
  - 真正的减法出现在：免 skeptic、免第三轮 gate、免 `/opsx:verify` 与 code-simplifier，理由都写进了 Close。
- 待下一个 R1 小 change 看「免」一侧会不会漏出问题，再判 GREEN 是否成立。

## 2026-09-23 — hook 注册片段用相对路径：守卫在子目录里静默失效（v5.5，改 `hooks/README.md` 注册片段）

new_review_create 的 `n2-final-edit` B 组，大量工作在 `runs/n2-01` 子目录里做。整个期间每个工具调用都刷
`The argument '.claude/scripts/warn-backlog-size.ps1' to the -File parameter does not exist`，
用户问「是什么问题」才查。**这是 RED：不是噪音，是安全网失效。**

| # | 观察 | 处置 |
|---|---|---|
| 1 | **hook 的工作目录跟着工具当前 cwd 走，不是项目根。** 注册片段写的相对路径 `.claude/scripts/*.ps1`，会话一 `cd` 进子目录就解析到 `<子目录>/.claude/scripts/`（不存在）。hook 是 non-blocking 的，失败不阻断执行 → 表现为刷屏，**实际是 `warn-destructive-git` 与 `warn-backlog-size` 在子目录里全程是瞎的**。那天没触发破坏性 git 操作是运气，不是守卫拦住了 | 注册片段 6 条全部改 `powershell -NoProfile -File "$CLAUDE_PROJECT_DIR/.claude/scripts/<name>.ps1"`；根因与探针读数写进 README 正文，免得下次改回相对路径 |
| 2 | **探针实测**（临时在 hook 命令前加一行 echo，触发后读出、随即移除）：`cwd=/e/opc_project/new_review_create/runs/n2-01  dir=[E:/opc_project/new_review_create]`。一次坐实两件事：① hook 的 cwd 确实是子目录（根因）；② `$CLAUDE_PROJECT_DIR` 由 Claude Code 在 hook 执行时注入，值用**正斜杠** | 故 `"$CLAUDE_PROJECT_DIR/.claude/..."` 在 Windows 上拼接安全，不会有反斜杠转义问题。**外层引号不可省**——项目路径含空格时会被拆成多个参数 |
| 3 | 变量在 **Bash 工具**环境里是空的（`echo $CLAUDE_PROJECT_DIR` → 空），只在 hook 执行时注入 | 不能靠工具侧 echo 来验证，必须用探针 hook。这也是为什么「pipe-test 通过」不足以证明 hook 生效 |
| 4 | **同一守卫的第二次失效形态。** 2026-09-11 条目「既有 1」记的是 `warn-destructive-git` 只挂 `Bash`、PowerShell 调用从未被看住（matcher 缺口）；这次是同一个守卫的**路径**缺口。两次都是静默失效、都靠人偶然发现 | 迁移通用动作 ③ 已核对 matcher，建议同时核对**路径形态**；更根本的是：non-blocking 守卫没有「我还活着」的信号，失效与从未触发在输出上无法区分——记支线，下次 v5.6 考虑给守卫加一条可验证的自检路径 |

**修复与验证**：项目侧 5 条 hook 改完后 JSON 解析校验 5/5、子目录实跑不再报错（commit `e0585a3`，已 push）；
工具包侧注册片段 6 条改完后**按「可直接粘贴的合法 JSON」解析校验**通过（`json.loads` + 逐条断言前缀
`powershell -NoProfile -File "$CLAUDE_PROJECT_DIR/` 与后缀 `.ps1"`），commit `f6427a7`。
无接口变化，不升版本。

**顺带**：`warn-backlog-size` 当天在项目根响了四五次，每次都是收工写 Now 段即超 8KB。守卫本身工作正常，
但若每次收工都要压一轮，可能是 Now 段预算偏紧——归项目侧，记 new_review_create 下次 route check 看。

## 2026-09-20 — energy 首个纯文档项目：立项 + 第一个 R1 change 同 session DONE（v5.5，未改工具包）

energy（研究项目，产物是文档不是代码）用 v5.5 立项并走完 constraints-inventory（R1）。工作流对无代码项目
可用，唯一形态差异是 Verify = grep 结构断言 + 人工验收。观察 4 条，均为 GREEN 或项目侧处置，不改 skill：

| # | 观察 | 处置 |
|---|---|---|
| 1 | R1 critic（清单 2、5 条）抓出 4 blocking：C locale 下 grep 按字节匹配全角标点（`：` 与 `，` 首字节同）、`<[^>]+>` 占位符断言误伤正文、S3 失败态与 Exit 矛盾、口述事实无来源标签。critic 自建 19 行样本实测五条 grep | 项目侧改 `LC_ALL=C.UTF-8` + `grep -P` + 定长格式 + 专用占位 token；沉淀知识库。证明 R1 也值得跑 critic |
| 2 | Reviewer FAIL（2 blocking 均一行修）：「待复核」这类无主待办绕过 `待补` 断言 | 项目侧统一 token + 触发条件；断言要覆盖同义词 |
| 3 | 「每迭代一个 task」与 subagent 后台并行：T1 五个 Sonnet 检索 subagent 并行、主会话同时写 T2，按 commit 粒度各自独立提交，无冲突 | 按 commit 粒度理解即可，skill 不改 |
| 4 | 第一个 subagent 发现的绕法（.gov.cn 直连失败、Jina 代理可读）没有传给已在跑的其他 subagent，A2 多派一轮补核 | 派发前把已知绕法写进 prompt；dispatch-prompt 的 Context 槽可提示「同批其他 agent 已知的环境事实」——观察位，复发再改模板 |

## 2026-09-11 — new_review_create 迁移回灌（v5.5 补丁；340KB backlog、45 归档）

new_review_create（v4 立项，OpenSpec）按 v5.5 完成迁移（3 commits，未 push，主线段与 Now 待人
逐行确认）。回报 6 条真踩 + 6 条替人拍的判断 + 4 条既有状态 + 4 条建议。处置：

| # | 观察 | 处置 |
|---|---|---|
| 1 | 含中文字面量的 echo 测试脚本无 BOM → PS 5.1 按 GBK 读，引号被吞，整脚本解析失败 | README：测试脚本含中文必须带 BOM，或脚本 ASCII + 夹具按字节写 |
| 2 | 工具命令里内联 `Remove-Item -Recurse -Force` 被 harness 静态拦截 | README：清理放 .ps1 里或留给系统 |
| 3 | warn-backlog-size 的 Bash 用例载荷要带 `cwd`；README 措辞让人以为是进程工作目录，第一版得 0 差点误判失效 | README 用例表改写，给出载荷形状 |
| 4 | 340KB backlog 读不下：Read 单次 25K token，归档区密度 3 倍，按行切块撞上限 | 瘦身段：超 100KB 先量字节再按字节切块 |
| 5 | Bash 里 Python 打印中文要 `PYTHONUTF8=1` | README + 瘦身段 |
| 6 | 行号映射 off-by-one 被「每行恰好归属一次」断言抓住 | 瘦身段：脚本搬迁配方（映射 + 断言 + 先算后写） |
| 判 1 | **heavy-test 模板极性缺口**：`addopts = -m 'not e2e'` 已让裸跑安全，模板「裸跑即拦、`-m` 即放」会拦日常命令、放行 `-m e2e` | Day-1 三问改四问，第 2 问「裸命令是否已由配置默认安全」，是则不装；模板头注加 PRECONDITION；Step 3 落点措辞同步 |
| 判 6 | 「迁移 commit <hash> 待确认」写不进自身，多一个 pin commit；skill 说一个实际 2+1 | 迁移段：不写 hash 写主题；docs commit 可多于一个 |
| 既有 1 | 旧 settings.json 的 warn-destructive-git 只挂 `Bash`，PowerShell 调用从未被看住（finance_tool 同） | 迁移通用动作 ③ 加 settings.json matcher 核对 |
| 既有 2 / 3 / 4 | CLAUDE.md 声称的 $PROFILE wrapper 不存在；项目级 v4 skill 副本两处被扫描；CRLF/LF 混用 | 引用清扫 / Step 0 删副本已覆盖；行尾无害 |
| 建议 4 | GUIDE §6 写 `retros/`，value-review 写 `openspec/retros/` | §6 行改为与 value-review 一致 |

判 2–5（主线板块推断、叙事只留 git、会话块归档归属、Watch-Item Lifecycle 段保留）是项目决策，
待用户在 new_review_create 逐项确认，不进工具包。正面确认：bypass 模式下 hooks 照常触发；
`openspec update` 非交互干净；先瘦身再挂 hook 的顺序对，瘦身窗口内 PostToolUse 一次没响。
无接口变化，不升版本。

**GREEN 观察（2026-09-14，new_review_create 首个 R2 change 走完 apply → Close → archive，change-loop 两处观察位回报）**

- 观察位（Close 归档）：本次用 `openspec archive <id> -y` CLI 直接归档，未走 `/opsx:archive` skill——CLI 只合 delta、建主 spec；`## Architectural Decisions` 的 Source 行、Superseded 改写、`validate --specs`（不带 `--strict`）三件全是事后按 config.yaml archive guidance 手补，无一项由工具自行出现。tasks.md 头部的 Loop Contract 在本 session 接手时已存在（propose 阶段由上一 session 写入）；rules.tasks 是否自动生成，本 session 无法判定。
- 评估位（R1 lite schema）：本 change 是 R2，未触发。
- 顺带：单 heredoc 里含多个 `'''` 三引号块的 Python 补丁脚本在 Bash 工具下两次「unexpected EOF while looking for matching quote」；改为 Write 到 scratchpad 再 `python <file>` 稳定。归属 harness 而非工具包，记此备查。
- 顺带 2（2026-09-15，同项目 R1+R2 两个 change）：Bash 工具的 heredoc（含 `<<'EOF'` 引号定界符）会把内容里的 `\n` 折成真换行——`sed` 替换串与 python heredoc 补丁两次把测试文件写坏（unterminated string literal）；含反斜杠的补丁一律 Write 到 scratchpad 再执行。另：`tail -1` 结尾的管道吞掉 pytest 退出码，一次红树被 commit（已 `reset --soft` 撤回）；guarded commit 改为解析 `N passed` 且无 `failed|error` 才提交。归属 harness / 主循环纪律。
- 顺带 3（2026-09-15）：OpenSpec 1.13 对本项目 `config.yaml` 打印「Guidance for operation 'archive' must be an array of strings, ignoring this operation's guidance」——archive guidance 三条被整体忽略（propose/archive 时可见）。模板 `templates/openspec-config.yaml` 的 archive.guidance 有含 `*Source: …*` / 反引号的长句，疑似被 YAML 解析成非字符串；未验证根因，记 toolkit 支线。


**GREEN 观察补测（2026-09-22，new_review_create `n2-fourth-round-package`，同两处观察位）**

- 观察位（Close 归档）：**与 09-14 同结论，第二次确认**。`openspec archive <id> -y` 输出只有
  「Specs to update / Applying changes / ~ 1 modified / archived as …」，`## Architectural Decisions`
  的条目与 `*Source: change `<id>` (archived <date>)*` 行**没有自行出现**，是事后按 config.yaml
  archive guidance 手补的。`validate --specs`（不带 `--strict`）同样是手跑。⇒ 该 guidance 是给
  agent 读的提示，CLI 侧无任何实现；观察位可以关掉，结论稳定。
- 观察位（Loop Contract 来源）：**09-14 无法判定的那一问，本次可判定——是手写的**。本 session
  自己走完 propose：`openspec instructions tasks --change <id> --json` 返回的 `rules` 里确实带着
  项目 config.yaml 的 `rules.tasks`（「文件头部先写 change-loop 的 `## Loop Contract`」），但它是
  **注入给 agent 的约束文本**，不是模板里的占位段落——`template` 字段里没有 Loop Contract 结构。
  ⇒ rules.tasks 起作用的方式是「让 agent 记得写」，不是「自动生成」。两者在可靠性上差一个量级：
  agent 忘了就没有，而 hook/模板忘不了。若要它必不缺，应进 templates 或 hook，不是进 rules。
## 2026-09-11 — finance_tool 迁移回灌（v5.5 补丁；首个 OpenSpec 项目）

finance_tool（v5.0 立项，OpenSpec，12 归档）按 v5.5 完成迁移，无人值守走「先提交后确认」。
回报 7 条真踩 + 5 条顺手确认。核实与处置：

| # | 观察 | 处置 |
|---|---|---|
| 1 | 项目 `.claude/skills/` 有 v4 副本（含死的 toolchain-refresh），用户级是 v5.5；两处都被扫描，同名谁生效不透明 | Step 0：项目级工具包 skill 副本一律删除，只留用户级一份 |
| 2 | `openspec config profile` 无非交互加单 workflow 的方法（本机核实：只有交互选择器或 preset）；该会话直接改全局 config.json 加 update / sync（现为 core 六个 + verify） | Step 0 写明：非交互只能编辑 config.json 的 workflows；机器级，影响所有项目，是期望状态 |
| 3 | `openspec update` 整体覆盖生成文件；事后才查无本地定制 | v5.1→v5.2 段：update 前先 `git log` 生成目录确认无定制 |
| 4 | 交互会话但 harness 说用户不在实时看，按无人值守先 commit | 迁移段加判定：以 harness 说明为准，拿不准按无人值守 |
| 5 | R1 归档只有 spec-lite.md，无 proposal.md | 瘦身①、change-loop Errata、GUIDE §6 都注「R1 为 spec-lite.md」 |
| 6 | 删 skill 不等于删引用：living spec 仍写 toolchain-refresh、「NORTH_STAR.md MUST NOT 被修改」 | 迁移段加「引用清扫」：CLAUDE.md / backlog 直接改，living spec 记支线走 change-loop |
| 7 | `git rm` 后 `git add -A -- <已删文件>` 报 pathspec | 不记（git 常识） |
| 顺手 | warn-backlog-size 当场生效，瘦身期间每条命令都响 | 迁移段：hooks 重部署放瘦身之后 |
| 顺手 | 项目自有 warn-due-checkpoints：BOM + 中文 + 无 OutputEncoding，SessionStart 乱码 | 迁移段：项目自有 hook 按写法法则体检，不合规记支线 |
| 顺手 | Git Bash `!` 前缀把 `/c` 改写成 `C:/`，我给的 `chcp 65001` 没跑 | README / GUIDE §4：Git Bash 里写 `cmd //c` |
| 顺手 | core.autocrlf=true 下 LF 文件 commit 刷 CRLF 警告 | 无害，不动 |
| 乱码 | 该会话按配方跑前 65001、跑后恢复 65001，终端仍在跑用例期间被画坏（ASCII 被吞 = cp936 把 TUI 的 UTF-8 多字节当双字节解） | **根治**：echo 用例改在独立隐藏控制台跑（`Start-Process cmd -WindowStyle Hidden -Wait -PassThru`），`chcp` 永远打不到会话窗口。本机验证：子控制台设 437、父控制台前后都是 936、exit 2 与输出正常捕获 |

正面确认：cp936 + 中文载荷 + 坏 JSON 全过；Tier 1 两个 hook 在会话里真拦住了 Skill 与 Write。
无接口变化，不升版本。

## 2026-09-11 — zd-tool 迁移回灌（v5.5 补丁，无项目动作）

zd-tool（v4.1 立项的小型项目）按 v5.5 完成迁移，回报 6 条 toolkit 项 + 2 条通用坑（后者由该会话
自行入知识库）。逐条核实后处置：

| # | 观察 | 处置 |
|---|---|---|
| 1 | **Tier 1 heavy-test hook 对字面量也拦**：commit message 里「bare pytest」命中 `\bpytest\b`，`git commit` 被硬拦。README 只记了 Tier 2 的同形误报，Tier 1 后果不同 | README「已知误报」补 Tier 1 条目 + 绕法（`git commit -F <file>` 或换措辞）；模板头注与提示语同样写明。不改正则：加「命令位置」判断会与 runner-name split、`python -m pytest`、`VAR=1 pytest` 前缀互相绊，静默失效的代价大于每项目一次的误报 |
| 2 | `~/.claude/my-work-skill.toolkit-path` 带 UTF-8 BOM（PS 5.1 `>` 默认写 BOM，PS 读吞掉所以一直没事，bash / python 读到 `﻿`）。该会话已无 BOM 重写；本机核实两个标记文件现均无 BOM | bootstrap Step 0 写明两个标记文件无 BOM 写入（`[IO.File]::WriteAllText` + UTF8Encoding($false)），已有带 BOM 的同法重写 |
| 3 | 瘦身步骤②「剩余交接叙事删（git 有）」用户不接受：要求逐 change 的开工前记录 / 收工摘要补进各归档；分两次 commit 才到位 | 步骤①加「逐 change 记录整段追加到该 change 归档末尾（`## Migrated notes`）」，②改为「挂不到任何 change 或文件的才删」 |
| 4 | heavy-test 模板占位符不止三个：提示语与头注里还有 `<TEST_CMD>` `<SAFE_FILTER_EXAMPLE>` `<SAFE_FILTER>`（本机核实：6 种 token） | 模板改为**恰好三个** token（提示语指向 CLAUDE.md Stack 段的 filter 示例，头注改普通措辞）；README 填空段加「填完 `grep -E '<[A-Z_]+>'` 为空」 |
| 5 | 正面：settings.json 新加 PostToolUse 同 session 立即生效，不用重启 | README 写明，「挂载后真跑一次」可当场做 |
| 6 | echo 配方把 `2>&1` 放进 cmd 字符串内部，stderr 与 exit 一次拿到 | README 配方加 `2>&1` |

验证：模板改后 Python 驱动 32/32 重跑通过；用 zd-tool 参数填充后 `grep -E '<[A-Z_]+>'` 为空。
无接口变化、无项目动作，不升版本号。

## 2026-09-11 — v5.5 用户裁定：无人值守迁移先提交后确认（B1）；观察位 #7 升级为规则（B2）

- **B1**：bootstrap 迁移段改为「有人在场确认后落盘；无人值守可先落盘并单独提交，backlog Now
  悬而未决记『迁移 commit <hash> 待确认』，不同意 revert」。依据：迁移只改文档，git 可逆；sports
  实跑证明卡在确认上会让自治会话停摆。新项目立项（Step 2）不变——brainstorm 本身就要人在场。
- **B2**：观察位 #7 命中 1 次即升级（用户裁定，不等第二次）：templates/CLAUDE.md North Star 段删
  「当前阶段重点」，改为指向 backlog Now；bootstrap Step 1 四要素改三要素；GUIDE §6 归属表同步；
  value-review 观察位表移除 #7 并记升级。迁移 v5.4 → v5.5 = 项目 CLAUDE.md 删该行。
- 观察：观察位机制首次走完「AI 检测 → 告知人 → 人拍 → 升级为规则」闭环，从命中到升级同一天。

## 2026-09-11 — v5.4 sports 首次迁移回灌：echo 配方假阳性、hook 输出编码、迁移起点推断

### RED（改前证据；形态 = 首个迁移项目的实测报告 + 本机复现）

- sports（v5.0 立项的小型项目）按 v5.3 跑「部署工作流」，无人值守完成迁移（3 commits，5 hooks，
  echo 18/18）。回报 7 条 toolkit 缺陷 + 3 条流程观察（原文：sports scratchpad
  `deploy-issues-2026-09-11.md`）。
- **A1 高**：hooks/README 与 bootstrap 的 echo 配方 `cmd /c "... & echo exit=%errorlevel%"` 永远打 0——
  cmd 单行在执行前展开 `%errorlevel%`。本机复现：README 形式 0，`cmd /v:on` + `!errorlevel!` 2，
  PowerShell `$LASTEXITCODE` 2。今天 v5.2 的 32/32 是 Python 读 returncode，所以没撞上；照 README
  做会把失效的 Tier 1 判成通过——正是「静默死掉的 hook 比没有更坏」。
- **A2 中**：脚本只设 InputEncoding，stdout / stderr 仍按控制台代码页 936 编码；输出里引用输入原文
  （被拦的命令）的中文在会话里乱码。本机复现 stdout 与 stderr 同样：无 OutputEncoding 时 cp936
  字节、加一行后 UTF-8 字节，exit 不变。附带发现：子进程 `chcp` 改的是共享控制台的代码页（子 cmd
  设 437 后主控制台查到 437），用户会话乱码到重启就是这个——配方没恢复代码页。
- A3 低：两个 Tier 1 block 的提示语假定 OpenSpec（小型项目被拦时指路 /opsx:propose）。A4 中：v5.3 前
  立项的项目无 `版本:` 行，迁移段「从 Toolkit 行版本起」无处读，sports 用 commit 日期对 tag 日期推出
  v5.0。A5 低：「暂无重测试」无落点，下个 session 重问三问。A6 低：warn-backlog-size 挂载真跑要造
  超标文件，无配方。A7 低：warn-destructive-git 对命令文本字面量也响（写 fixture / 文档），只记不改。
- 流程观察：B1 迁移「人确认后落盘」与无人值守冲突，sports 先 commit 后确认；B2 value-review 观察位
  #7 命中 1 次（CLAUDE.md「当前阶段重点」停在已收官的 M0），已按处理法改指向 backlog Now；
  B3 操作教训：ASCII 检查用 python 读字节（`grep -P` 在非 UTF-8 locale 报错且 `|| echo` 给假通过）、
  一条命令只做一件事（heredoc 后半段解析失败但前半段已落盘）——本仓库今天两次踩同一坑。

### 修复（v5.4）

| 项 | 处置 |
|---|---|
| A1 | hooks/README、bootstrap Step 3、GUIDE §4：配方改 PowerShell 读 `$LASTEXITCODE`，写明 `%errorlevel%` 陷阱与 `/v:on` 替代；跑前记代码页、跑后恢复 |
| A2 | 6 个脚本补 `[Console]::OutputEncoding = UTF8`；写法法则改「stdin 和 stdout / stderr 都显式 UTF-8」 |
| A3 | block-replaced-skills / block-superpowers-specs-dir 提示语改栈无关（change-loop 路由 / SPEC-lite / docs/changes；OpenSpec 项目对应 propose / apply / openspec/changes） |
| A4 | bootstrap 迁移段：无 `版本:` 行按形态推断起点（NORTH_STAR / PROTOCOL / warn-toolchain-stale → v4；无 Now / 主线 → v5.0；hook 无 stdin UTF-8 → v5.1；config.yaml 无 operations → v5.2；hook 无 OutputEncoding → v5.3；拿不准取更早） |
| A5 | Step 3：「暂无重测试」落点 = CLAUDE.md Stack 一行 + backlog 支线一行（触发：出现重型测试），之后不重问 |
| A6 / A7 | README 补 warn-backlog-size 真跑配方（备份 → 追加 9KB 中文 → 触发 → 恢复 cmp）；A7 记为已知误报 |
| B3 | 写法法则补「ASCII 检查用 python 读字节」 |
| 版本 | VERSION v5.4；迁移段 v5.3 → v5.4 = hooks 重部署 + 新配方重跑 echo（sports 也会被版本戳再触发一次——这正是它该干的） |
| 待人拍 | B1 自治会话可否先提交后确认；B2 观察位 #7 是否升级为规则（删模板「当前阶段重点」改指向 backlog Now） |

### 验证（2026-09-11）

- 本机复现 A1 三种配方（0 / 2 / 2）、A2 stdout 与 stderr 字节对照、chcp 泄漏（437 → 恢复 936）。
- 6 个脚本改后 Python 驱动 32/32 重跑通过；README 新配方对 block hook 实跑 `exit=2`，代码页跑前
  跑后一致（65001）。
- 复现脚本本身踩了 B3 的坑一次（BOM-less UTF-8 .ps1 含中文被 PS 5.1 按 cp936 读，字面量变
  mojibake）——再次印证脚本只含 ASCII 的法则；测试夹具用 UTF-8 字节写文件。
- **toolkit 会话自己也把用户终端弄乱了一次**（用户截图为证，重启才恢复）：复现 A1 / A2 时在 Bash
  与 PowerShell 两个工具里都跑过 `chcp 936`，第一次探针没先记代码页。哪一次调用打到了用户终端
  无法从证据锁定（Bash 工具的控制台在用户重启后仍读 936，可能是独立控制台且系统默认即 936；
  PowerShell 工具那次跑前跑后都读 65001）；机制本身已验证。教训写进 README 配方：记代码页必须在
  任何 chcp 之前，用 try/finally 恢复；已乱时 `chcp 65001` 即刻恢复，不必重启。本会话之后不再
  跑 chcp。

### GREEN 观察位（sports 重跑 v5.3 → v5.4、其余三项目迁移时回填）

- ① 版本戳是否在 sports 下次 session 触发 v5.4 迁移；② 新配方 exit 是否如实（block 用例 2）；
  ③ 迁移起点推断是否与实际立项版本一致；④ 「暂无重测试」是否不再被重问。

## 2026-09-11 — v5.3 版本戳：机器级 skill 与项目文件的漂移可检测

### RED（改前证据；形态 = 用户提问 + 本机实测）

- 用户提问：skill 装在机器用户级，各项目在不同时间部署；机器 skill 更新后项目仍是旧版部署，
  未执行中 / in-progress 两种项目会不会冲突，有什么机制。
- 本机实测（v5.2 部署当日）：finance_tool 与 new_review_create 的项目文件都停在 v5.0 时代
  （无 Now / 主线段，backlog 12.7KB / 340KB；无常设授权；hooks 含已切除的 warn-apply-phase /
  warn-toolchain-stale，Tier 2 旧写法模型看不见，Tier 1 无 stdin UTF-8），机器 skill 已是 v5.2；
  finance_tool CLAUDE.md 还留着「subagent 需确认」条款——项目 CLAUDE.md 优先级高于 skill，
  这条会压掉 v5.1 起的常设授权，且无任何报错。两项目均无在途 change。
- 根因：① bootstrap Step 0 在任何项目里跑都覆盖机器级 skill，立新项目 = 静默升级所有老项目的
  skill 层；② 项目文件与 skill 都没有版本戳，漂移只能靠 Session Start 的形态启发式（North Star /
  Now / 主线）撞上，config.yaml、hook 写法、旧规则条款都不在检查范围。
- 冲突分四类（危险降序）：优先级倒置（旧项目规则压新 skill，静默）；harness 漂移（旧 hook
  看不见 / 放行，模型无法自察）；形态不匹配（有部分兜底）；在途 change 跨版本（最安全：状态在
  文件，Loop Contract 四字段 v4.1 起未变，新增行 Close 补）。

### 修复（v5.3）

| 项 | 处置 |
|---|---|
| 版本戳 | 仓库根 `VERSION`（= tag）；bootstrap Step 0 部署 skill 后写 `~/.claude/my-work-skill.toolkit-version`；Step 2 与迁移收尾把版本写进项目 CLAUDE.md Toolkit 行 |
| Session Start | templates/CLAUDE.md 第一步改为比对 Toolkit 行版本与机器标记文件，不等或缺失 → 先迁移再路由；形态检查保留作兜底 |
| 迁移时机 | bootstrap 迁移段：绿树 task 边界、单独 docs commit、在途契约不动、Close 补行；Toolkit 行改版本 = 迁移完成的定义；v5.2→v5.3 段只补版本行 |
| 兼容承诺 | GUIDE §5 接口表：CLAUDE.md / backlog 段名、Loop Contract 四字段、路由三行、hooks 清单、config.yaml 键、版本戳；minor 只增不改不删，改 = major + 迁移 |
| 不做 | SessionStart hook（先文本比对；模型跳过再降 hook，零误报场景）；项目级 `.claude/skills/` 钉版本（隔离彻底但改进不再自动到达；版本戳无论如何先做） |

### 验证（2026-09-11）

- 本机部署 v5.3 skill 副本并写标记文件 `~/.claude/my-work-skill.toolkit-version` = `v5.3`；两个
  存量项目 CLAUDE.md 无版本行 → 下次 Session Start 按「任一缺失」触发迁移（预期）。
- 存量项目迁移本身是各项目实践，用户逐项目跑 bootstrap 确认落盘。

### GREEN 观察位（两个存量项目迁移时回填）

- ① Session Start 是否真的先比对再路由（还是直接开工）；② 迁移 commit 是否落在绿树 task 边界；
  ③ finance_tool 旧确认条款是否被 grep 删除；④ 迁移后 Toolkit 行版本是否改为 v5.3。

## 2026-09-11 — v5.2 WORKFLOW.md 退役：hooks/ 落地、archive 交回 OpenSpec、opsx 约定下沉 config.yaml

### RED（改前证据；形态 = 官方文档核实 + 存量项目实测，非运行时失败）

- 用户判断：WORKFLOW.md v3.6 的流程已全部抽象进 skill 并迭代多轮，留着无意义（8 月 9 日条目
  「第 6 部分是否保留属产品决策」至此裁定）。核实活依赖（skills / templates / GUIDE / README）
  只剩三块：附录 G hook 源码（bootstrap Step 3，唯一无家的内容）、§5.8.1–5.8.4 archive
  （change-loop Close）、§5.4.1 R-revision（change-loop 正文本就没有，只剩 GUIDE §2 一个名字）。
- OpenSpec 1.5.0（上次对齐，2026-06-28）→ 1.13.0（2026-09-09，8 个 minor）核实（npm registry +
  docs/*.md + CHANGELOG 一手）：① `openspec archive` 自动合并 ADDED/MODIFIED/REMOVED/RENAMED、
  首次归档自动建主 spec、delta 的 `## Purpose` 被采用（1.7）、`retire_capabilities`（1.8）——
  §5.8.2/5.8.3 手工 seed / merge 过时，只剩工具包自己的 `## Architectural Decisions` 约定是活的
  （finance_tool 5 + new_review_create 14 个主 spec 全有此段）；② `/opsx:update`（1.6）覆盖
  R-revision「停 apply → 改 spec → validate → 继续」；③ 1.8 起 normal 模式不强制英文 SHALL/MUST、
  1.11 起 strict 对 Purpose 占位报失败——§5.8.4 的 `--strict` 会误伤；④ `openspec/config.yaml` 的
  context / rules.<artifact> / operations.apply|archive.guidance（1.7）是官方项目级注入机制，经
  `openspec instructions` 进每个 opsx skill 的 prompt——两个存量项目的 config.yaml 都只有
  `schema:` 一行，从未用过；⑤ 两个存量项目都缺 `/opsx:update`（生成于 1.5.0 / 1.11.0），需
  `openspec update`。
- 用户裁定：约定下沉 config.yaml（只放 opsx 流程内才用到的条目，权威仍在 change-loop）；R1 改用
  自定义 schema 记支线不做；validate 改 normal。

### 修复（v5.2）

| 项 | 处置 |
|---|---|
| 附录 G | `hooks/`：6 个真实 .ps1（4 个自附录 G + bootstrap 内联的 2 个迁出）+ README（原则 / 清单 / settings.json 片段 / heavy-test Day-1 三问 / echo 用例表）。全部按 v5.1 写法法则写成：ASCII、stdin UTF-8、坏 JSON exit 1、Tier 2 用 JSON additionalContext——Tier 1 三个旧脚本原先没设 stdin 编码，中文载荷会解析失败静默放行，此次一并修 |
| §5.8 archive | change-loop §5 Close 自包含：`openspec archive <id> -y` → Decisions 追加（Source / Superseded）→ `validate --specs` + `list`，不加 `--strict`；§5.6/§5.7 改为具名 `/opsx:verify` / code-simplifier |
| §5.4.1 | GUIDE §2 回退项改 `/opsx:update` |
| 第 1 / 第 3 部分 | bootstrap Step 0 内联 superpowers 安装三条命令；Step 2 内联 ARCHITECTURE.md 一句 |
| config.yaml | 新模板 `templates/openspec-config.yaml`：context（Stack 同步 + SHALL/MUST 保留 + 测试命令纪律）/ rules.tasks（Loop Contract 头部、task 带验证）/ rules.specs（Purpose）/ operations.apply（一 task 一迭代、超范围 SPLIT）/ operations.archive（-y、Decisions、validate、Errata）；bootstrap Step 2 生成，迁移段加 `openspec update` + 补 config + 重部署全部 hook |
| 指针 | templates/CLAUDE.md Toolkit 行、GUIDE 头注 / §5 v5.1→v5.2 表 / §6 Decisions 行、README 目录树 / 修改约定 / 版本表 |
| WORKFLOW.md | `git rm`；原文永在 tag v4.1 / v5.0 / v5.1；docs/specs、docs/plans、本文件历史条目的引用不改（指向 tag 中的文件） |

### 验证（2026-09-11）

- hooks/ 6 个脚本 echo 用例 32/32 通过（Windows PowerShell 5.1，`cmd /c "chcp 936 >nul & powershell
  -NoProfile -File x.ps1 < in.json"`，in.json 无 BOM UTF-8 含中文；heavy-test 模板按 zd-tool pytest
  参数填充，含 `python -m pytest` 陷阱用例）：Tier 1 block exit 2、放行 exit 0；Tier 2 命中输出一行
  JSON additionalContext、未命中静默；warn-backlog-size 中文路径超标 exit 2；所有脚本坏 JSON exit 1。
  驱动脚本在 scratchpad，不入库。
- 活文件 grep：skills / templates / GUIDE / README / hooks 无 WORKFLOW / 附录 G / R-revision 引用
  （bootstrap 迁移段「删项目内 WORKFLOW.md 副本」是 v3/v4 迁移动作，保留）。

### 支线与 GREEN 观察位（下个 OpenSpec 项目 change 回填）

- **支线：R1 改用 OpenSpec 自定义 schema**（`openspec schema init lite --artifacts "specs,tasks"`，
  `openspec new change x --schema lite`）取代非标 `spec-lite.md`——收益：R1 进 status / archive /
  主 spec 合并；陷阱：schema 无 id 为 `specs` 的 artifact 则永不合并主 spec。触发：下一个 R1
  change 路由时评估，先在一个项目试跑。
- 观察位：① 下一个 R2 归档，`/opsx:archive` skill 是否按 config.yaml archive guidance 维护
  Decisions 段且不加 `--strict`；② 下一个 propose，tasks.md 头部是否出现 Loop Contract
  （rules.tasks 注入是否生效）；③ 存量项目 `openspec update` 后 `/opsx:update` 是否可用，旧 change
  是否因 1.8+ 校验变严（MODIFIED 漏 scenario、子任务计入进度）而 validate 失败。
- 检测点（2026-09-11 晚补，用户问「AI 当时能感知吗」）：项目 session 不读本文件，检测器必须在它
  加载的文本里——支线写进 change-loop §2 R1「评估位」，观察位 ①② 写进 §5 Close「观察位」，命中
  即回报人并回填本条目；回报一次后由工具包侧删句。③ 已由 finance_tool / new_review_create 迁移
  部分回答：`/opsx:update` 可用，`validate --specs` 未报错（1.13.0 重生成后）。
- **支线回报（2026-09-12，new_review_create `r10-delivery-package`，首个 R1 试跑）**：`openspec schema init lite
  --artifacts "specs,tasks" --no-default` + `openspec new change <id> --schema lite` 一次成功（openspec 1.13.0）。
  `validate` 起初报「Change must have at least one delta」——一次性交付 change 无 capability delta；在
  `.openspec.yaml` 加 `skip_specs: true` 后 validate 通过、`status` 显示 `specs (skipped)` + `tasks [x]`、
  `list` 显示任务进度。spec 正文仍写在 `spec-lite.md`（schema 的 specs 模板是 delta 格式，不适合 R1 单文件）。
  ⇒ 结论：lite schema 可用于「进 status / list / archive」，主 spec 合并对 R1 无意义（本就无 delta）。
  archive 是否顺畅待该 change Close 回填。
  **Close 回填（2026-09-12）**：`openspec archive r10-delivery-package -y` 一次成功（`Task status: ✓ Complete`，
  目录移入 `archive/2026-09-12-r10-delivery-package/`，spec-lite.md / tasks.md / .openspec.yaml 原样保留），
  `validate --specs` 14 passed、`list` 无 active。R1 无 delta ⇒ 不涉及 Decisions 段与主 spec 合并，观察位 ①
  在本 change 不适用；观察位 ②：tasks.md 的 Loop Contract 是手写的（lite schema 的 tasks 模板只有三行占位，
  config.yaml `rules.tasks` 未注入——`openspec new change` 不生成 artifact 内容，只有 opsx propose 才会）。
  ⇒ lite schema 对 R1 可用，建议 change-loop §2 把「评估位」改为正式做法：`.openspec.yaml` 写
  `schema: lite` + `skip_specs: true`，spec 正文仍是 `spec-lite.md`。

## 2026-09-11 — value-review 补强三条 + 四个自检观察位（用户裁定）

- **触发**：用户问「value-review 设计是否周全」；作者对照 15 份 retro 的证据提出 7 点。用户裁定：
  前三条进正文，后四条记观察位，且**由 AI 在回顾时自行检测并告知，不靠人发现和提醒**。
- **进正文**（skills/value-review/SKILL.md）：① project review 新增「地图倒核」（剩余主线步全做完，
  判据真能达成吗；尺子错则位置全错，证据：review-engine 24 个质量 change 与 roadmap 交集为零而回顾
  照判健康）；② route check 第一行固定问人「这段时间你用下来最不满意的一件事是什么」（15 份 retro
  中真正有用的信号全来自人）；③ project review 建议前必须先写「停掉的最强理由」，写不出才允许
  [continue]（旧 North Star 检查从未失败过，不会失败的检查等于没有）。
- **观察位 #4–#7**：信号与升级方式表写进 skill 末尾「v5.1 观察位」段，检测点 = 每次 route check /
  project review；命中即在 retro 末尾写「观察位命中 #n」并告诉人。落在 skill 而不只在本文件，是因为
  项目 session 不读 FIELD-LOG——检测器必须在回顾时被加载的文本里。
  - #4 贬值检查连续 2 份只有定性判断 → 升级为强制 spike
  - #5 剩余步数连续 3 次不减 → 升级为趋势行
  - #6 连续 2 次 backstop 都判阻塞于同一外部事件 → 升级为 pause / 继续二选一
  - #7 CLAUDE.md 当前阶段重点与 backlog Now 不一致 → 删前者指向后者
- **GREEN 回填位**：首个真实周期后记录——问人那一行是否产出了程序没发现的信号；「停掉的最强理由」
  是否出现过写不出的情况；四个观察位各命中几次、AI 是否主动告知。

## 2026-09-08 — v5.1 主线锚定：四项用户报告 + 两条 harness 静默失效

### RED（改前证据；形态 = 用户实践报告 + 实测度量 + harness 实跑）

- **用户报告（v5 实践一轮后，原话要点）**：① backlog「越来越复杂……session 起始必读……AI 读着很耗
  token、容易有遗漏，人阅读起来也非常的不清晰」；② 起 fresh-context reviewer「经常被会话规则说无用户
  批准不允许调用 subagent 的规则挡……有时甚至自行就在本会话中直接跑了，脱离了工作流的设计」；
  ③ propose 产物「应该每次在生成后加一轮起 subagent 做内容的对抗式自检……确实每次都能自检出不少问题」；
  ④ value-review「只是在回顾……是否是技术自嗨」，要的是「最终想要的效果……主线路径是什么……是否偏离
  ……离主线还多远」，且「5 个 change 的触发……小 change 做完就到 5 个了……中间突然起一次，反而效果很差
  ……review 出来觉得要新开 change……只是在钻牛角尖解决一些支线的小问题」。
- **实测度量**：backlog.md——new_review_create 340KB / 2,326 行，zd-tool 185KB / 2,398 行，
  finance_tool 12.7KB / 38 行（单行最长 2.9KB）。retro——new_review_create 6 份 6→37KB，
  zd-tool 6 份 12→41KB，finance_tool 3 份 5→10KB；计数触发最短间隔 1 天。
- **结构化审读**（10 个 fresh-context reader，4 份 backlog + 14 份 retro + 1 份回顾输入；摘要见 v5.1 spec §2.7）：
  backlog 从未删除任何内容、交接叠 12–16 层、≥12 类内容无家；retro 逐 change 三分类 40+ 个 change
  零次判出 self-indulgence、North Star 检查从未失败、全部没有「终点→路径→距离」段、一个窗口 5/5
  archive 全是上轮 retro 提案、两个项目各一个单点兔子洞无人标注。
- **harness 事实 1**（claude-code-guide 查官方文档）：Agent 派发本身不触发权限、无任何系统规则要求先问
  人；只有 Workflow（多 agent 编排）有 opt-in 规则 → 「无批准不许派」是模型把后者错推到前者。
- **harness 事实 2（静默失效，实跑）**：Claude Code 2.1.259，三个探针 hook 挂在一次 `claude -p`：
  PreToolUse exit 0 + stdout 的标记**未出现**在模型回答里；PreToolUse JSON `additionalContext` 与
  PostToolUse exit 2 + stderr 的标记出现。⇒ 附录 G「Tier 2 = exit 0 + stdout」写法模型看不见，
  `warn-route-before-opsx` / `warn-destructive-git`（PreToolUse）自部署起一直静默失效；SessionStart
  类 hook（warn-toolchain-stale、finance_tool 的 warn-due-checkpoints）纯文本 stdout 本就进上下文，
  不受影响。FIELD-LOG 2026-07-07 的「hook 脚本实跑 5 用例」测的是脚本有输出，不是模型收到。
- **harness 事实 3（静默失效，实跑）**：PowerShell 5.1 按 ANSI（cp936）读无 BOM UTF-8——① 脚本含
  中文注释时可能吞掉后续字节：本次整行中文注释 → 本应输出的用例全部变成无输出、exit 0；评审者复现
  行内中文注释 → 吞掉 `}` 报解析错误 exit 1；改纯 ASCII 后通过。② **stdin 同样按 cp936 解**，而
  Claude Code 送的是 UTF-8：含中文的真实 backlog 载荷（奇数个汉字 + `\"`）让 ConvertFrom-Json 失败、
  hook 静默 exit 0——两位 fresh-context reviewer 用 zd-tool / new_review_create 的真实 backlog 内容
  独立复现。修法：读 stdin 前 `[Console]::InputEncoding = UTF8Encoding($false)`，坏 JSON 显式 exit 1。

### 修复（v5.1，契约 `docs/specs/2026-09-08-v5.1-mainline-anchoring-design.md`）

| 报告 | 修复 |
|---|---|
| ① backlog | `templates/backlog.md`（Now/主线/支线/Done，≤8KB，Now 整段覆盖、债务结转）+ GUIDE §6 归属表（含 docs/decisions.md、docs/watchlist.md）+ `warn-backlog-size` hook（PostToolUse，>8KB 报模型）+ bootstrap 瘦身迁移 |
| ② 拒派 / inline 替代 | CLAUDE.md 模板常设授权行（点名 Workflow opt-in 不适用）；change-loop §4 同句；Close 必填 `Gate:` 行，没跑 = DONE-ungated（zd-tool 2026-09-02 R1 推广） |
| ③ spec 自检 | change-loop §2 末 Spec critic（分级）；dispatch-prompt.md「Spec critic 变体」7 条清单（v3 §5.4 Step 4 压缩回装） |
| ④ 回顾 | value-review 重写：route check（终态/主线快照/支线/待做/偏离/距离/下一步）+ project review（North Star/判据/轨迹/死胡同/贬值/建议）；触发 = 主线里程碑 / 支线计数 ≥3（route check 后清零，外部事件阻塞时暂停）/ 4 周 backstop / 板块收官 / 8 周 / 模型换代，检查点在下一个 change 路由前；最多提 1 个主线 change；回顾只读 |
| harness 2/3 | bootstrap Step 3 两条写法法则（可见性 / 编码：ASCII + stdin UTF-8）；内联 `warn-route-before-opsx` 改 JSON additionalContext；`warn-destructive-git` 部署时同法改（附录 G 冻结不动）；`warn-backlog-size` 加 Bash/PowerShell 分支（bypass 模式下模型走 Bash 改文件） |

### 验证（2026-09-08）

- hook echo（PowerShell 执行，`cmd /c "chcp 936 >nul & powershell -NoProfile -File x.ps1 < in.json"`，
  in.json 为无 BOM UTF-8 且含中文）13/13：
  - A 中文目录下 12.9KB backlog.md + 含奇数汉字与 `\"` 的 content → stderr `backlog.md is 12.9KB; budget is 8KB ...` exit 2 ✅
    对照：同载荷、去掉 InputEncoding 行的脚本 → `bad stdin JSON` exit 1（原写法则静默 exit 0）
  - B 小 backlog.md（Edit 载荷含中文）→ 静默 0 ✅；C 其他文件 13KB → 静默 0 ✅；H 目录名为 backlog.md → 静默 0 ✅
  - D Bash heredoc 追加 backlog.md、cwd 下 12.9KB → exit 2 ✅；E 不涉及 backlog 的 Bash → 静默 0 ✅
  - F 8192 B → 静默 0 ✅；8193 B → exit 2 ✅；G 坏 JSON → `bad stdin JSON` exit 1 ✅
  - I `opsx:propose` → `{"hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"This project requires a change-loop route declaration ..."}}` exit 0 ✅；
    `opsx:proposed` / `change-loop` → 静默 ✅；坏 JSON → exit 1 ✅
- 模型可见性实跑（`claude -p`，haiku，三个探针 hook）：`{"seen": ["HOOKMARK-PRE-JSONCTX-4412", "HOOKMARK-POST-EXIT2-9905"]}`
  （PRE-STDOUT 标记缺席）。
- 存量项目 hook 脚本核查：4 个项目 24 个 `.ps1`，10 个含非 ASCII 字节（注释 / 字符串里的破折号、
  中文），实跑 Tier 1 hook 仍正常——编码陷阱未伤及存量；但 `warn-route-before-opsx` /
  `warn-destructive-git`（及旧项目的 warn-apply-phase）为 PreToolUse exit 0 + stdout 写法，模型看不见，
  需按 bootstrap Step 3 重部署。
- 尺寸（实测，定稿）：见本条目末「自检结果」表。

### 自检结果（8 视角 fresh-context 对抗评审，2026-09-08）

视角：用户意图保真 / 可执行性 / 跨文件一致 / 减法原则 / harness 事实（拉官方文档）/ 知识库约束 /
用 zd-tool 真实内容试穿模板 / hook 脚本实跑。117 条发现（47 blocking），首批 12 条 blocking 各经
3 个反驳者复核后，验证扇出因配额停止（用户叫停），其余由作者逐条核对裁决。采纳并落地的实质修正：

1. hook stdin 编码（两位 reviewer 独立实测）与 Bash 分支；「80 行 ≈ 8KB」假等式 → 统一 8KB 预算；
   8193 B 边界（先取整再比较）修正；坏 JSON 显式 exit 1；正则加尾锚；提醒文案改条件式事实句。
2. 支线计数触发：route check 后清零；检查点移到下一个 change 路由前（不在 Close 打断批次）；
   主线阻塞于外部事件时暂停；偏离判据与触发条件解耦并先写一行量。
3. 路由声明加 `主线:` 行；主线段只经回顾批准增删——堵住「Close 自报主线」让触发失效的口子。
4. R0 免 gate 明写；Gate 行覆盖 critic + reviewer；Loop Contract Exit 槽位同步 DONE-ungated。
5. 人裁定的家三处不一致 → `docs/decisions.md`；长尾 watch / 冰箱 → `docs/watchlist.md`；
   支线完成即删行；Now 覆盖前债务结转；外部事件 / 冻结步 / 前置探针有记号。
6. 首轮锚点（无 project-review 文件、模型换代定义、板块必有）；Session Start 缺段回退到 bootstrap；
   spec critic 与 R2 人批准的顺序；skeptic 定义；R1 critic 只做两条。
7. 迁移：删除项目 CLAUDE.md 的反向规则（finance_tool「主模型 subagent 先确认」）、重跑 Tier 2 hooks；
   瘦身给出判定顺序与人确认粒度。
8. 减法：删 CLAUDE.md 的 backlog 重复行、change-loop 内联触发表、value-review Common mistakes 与论证
   从句、dispatch 里给主循环的指令；WORKFLOW §5.8 指针收窄到 5.8.1–5.8.4。
9. 陈述纠错：SessionStart hook 可见（本条目「harness 事实 2」已改）；存量脚本「全部纯 ASCII」为假（已改）；
   「用户发起不重置锚点」是项目惯例非工具包规则（台账已注明）。

拒绝的主要建议及理由：把 spec critic 改为 R1 可选（用户原话「每次都能自检出不少问题」，改为 R1 只做
两条以控成本）；删 Outcome 三分类（它是写 Loop Contract 时的前瞻过滤，与回顾程序无关，只把箭头改为
「不开工，记支线」）；把 8KB 阈值提到 12KB（zd-tool 试穿 48 行 4.6KB 证明小型项目余量充足，中型项目
的长尾靠 watchlist 分流）。

尺寸（定稿实测）：change-loop 8.5KB / dispatch 3.4KB / value-review 5.6KB / bootstrap 9.7KB（含两段
内联 hook 源码）/ CLAUDE 2.0KB / backlog 1.7KB / GUIDE 8.8KB。change-loop 较 v5 的 6.2KB 增 2.3KB
（路由第三行、spec critic 段、授权句、Close 五行），token ≈2.3k，仍为 v4 的一半。

### Ablation 台账（本次切除 / 替换项）

| 切除项 | 守护的失败模式 | 复发信号 | 回装方式 |
|---|---|---|---|
| 逐 change 三分类（value-review 主体） | 技术自嗨连击 | 主线映射为「推进」但用户可见产物无变化连续 3 个 | 在 route check 第 2 项加三分类列 |
| 5 archive 计数触发 | 长期不回顾 | 4 周 backstop 到期前主线已偏且无人发现 | 恢复计数（只数主线 change） |
| 「用户发起不重置锚点」惯例（new_review_create 项目先例，非工具包规则） | backstop 被人为回顾稀释 | 人发起的回顾之后 4 周内主线漂移 | 恢复惯例 |

### GREEN 观察位（下个项目 / 首个瘦身项目回填）

1. backlog 是否稳定 ≤8KB；Now 段是否真被覆盖而非追加、悬而未决是否结转
2. route check 是否在主线边界自然发生；单份 ≤40 行是否守住
3. spec critic 首轮 [blocking] 数（预期 >0，否则清单失效）
4. 「无批准不许派 subagent」是否再现；Close 报告 `Gate:` 行出现率
5. 软警告 hook 改 JSON / exit 2 后，模型是否真的对提醒有反应（首次 opsx:propose 无路由时观察）；
   是否把 PostToolUse exit 2 误当 Write 失败而重试

## 2026-08-14 — v5 减法重构：RED 证据与 ablation 台账

### RED（改前证据；本次形态 = 使用投票 + 官方指导，非运行时失败）

- **使用投票**（43 环节全量标注，2026-08-14 session）：已死 = 双模型架构（#7/#39）、
  toolchain-refresh 常设化（#35/#36）；走过场 = spec 四件套人审（#16）、recitation（#18）、
  证据包格式（#25）、R-revision 仪式（#28）、NORTH_STAR 独立文件（#38，设计为人独占修改，
  实际已授权 AI 自动更新）；真实人工触点仅两个 = spec 前 brainstorm 问答、收尾真机验收。
- **官方指导**：Anthropic《Prompting Claude Fable 5》："Skills developed for prior models
  are often too prescriptive for Claude Fable 5 and can degrade output quality."
  官方点名仍需外部支撑的四样：文件化持久记忆（实测 3x）、fresh-context 验证 subagent、
  进度声明对照 tool result 审计、意图上下文+短指令范围纪律。OpenAI GPT-5.6 指南：
  保留清单（结果/成功判据/停止条件/硬约束）恰为 Loop Contract 四字段；矛盾规则比缺失更伤；
  删减用 ablation 方法论。
- **主观基线**（改后对照用）：Opus 4.6 → Fable 5 用户无明显「变强」体感（与外界普遍体感相反），
  假设为过度约束吞掉了能力增量。
- 设计契约：`docs/specs/2026-08-14-v5-subtraction-design.md`（五段逐段人工确认 + 两轮自检）。

### Ablation 台账（复发 → 记一行含当时模型 → 只定点回装，不整体回滚）

| 切除项 | 守护的失败模式 | 复发信号 | 回装方式 |
|---|---|---|---|
| 四行声明块→两行 | 跳过路由/模式判断 | 无声明出现 opsx/代码（warn-route-before-opsx 报） | 恢复格式块 |
| Mode B 白名单法条 | 未审视意图直奔 spec | spec 返工 / R-revision 上升 | 恢复谓词清单 |
| recitation | 长会话目标漂移 | 产出偏离 Outcome | 恢复每 task 复述 |
| Rationalization/Red flags 表 | 借口式绕规则 | 借口原话再现 | 定点恢复对应条目 |
| warn-apply-phase hook | apply 中途重跑 propose | 契约失效无法归因 | 重新注册 hook |
| toolchain-refresh 常设 | 工具静默腐烂 | 命令突然失效/文档漂移 | 恢复 skill 或例行 |
| 40% 上下文教条 | 上下文过载质量跳水 | 长会话遵循度衰减 | 恢复阈值纪律 |
| NORTH_STAR 独立文件 | 价值锚稀释 | self-indulgence 未被拦截 | 恢复独立文件 |
| cheap-model 规范块 | 降级派发质量事故 | 降级 subagent 产出胡编 | 恢复规范块 |

### GREEN 观察位（下个真实项目 / 首个迁移项目，结果回填本条目）

1. 无格式强制下 brainstorm 是否仍默认先行（头号观察位）
2. 两行路由声明出现率；spec 返工 / R-revision 频次
3. stuck 判据是否仍截住无效重试
4. token 对比：change-loop 注入量（16KB→~5KB）、CLAUDE.md 常驻量
5. 主观对照：「模型是否变聪明」体感 vs 上面的 RED 基线

## 2026-08-09 — bootstrap 三测（zd-tool，small 项目首次立项）

### RED：`SPEC.md` 文件名在 WORKFLOW.md 与 skills 层之间语义冲突

- **观察**：按 WORKFLOW.md 附录 B 的小工程布局，把项目永久设计文档命名为根 `SPEC.md`。
  随后跑 `toolchain-refresh`，Step 0 mid-change guard 立刻误判「有变更进行中」——它把根
  `SPEC.md` 的存在当作 R1 变更的标志。追查发现三处 skills 层定义一致且与 WORKFLOW.md 相反：
  change-loop §「Where SPEC-lite lives (R1)」规定非 OpenSpec 项目的**单次变更** spec-lite 写入
  根 `SPEC.md` 并在收尾时移入 `docs/changes/`；toolchain-refresh mid-change guard 同义；
  `templates/CLAUDE.md` Session Start Protocol 同义。而 WORKFLOW.md 第 6 部分（整节）、附录 B、
  附录 F 把它当项目永久 spec（含 Tasks / Decisions / Progress Notes 段）。
- **未拦截住的后果（若不改）**：① 每次 toolchain-refresh 永远只做 inventory，不做更新，且
  「被 guard 拦下」看起来是正常行为，不会报错；② 第一次 change-loop 收尾会把项目永久设计文档
  移进 `docs/changes/`。两个都是静默失败。
- **修正（减法式）**：不重写流程，只统一文件名 + 标注冲突。小工程永久设计文档改名 `DESIGN.md`
  （WORKFLOW.md 第 6 部分全节、附录 B、附录 F、Layer 图、小工程核心循环图共 11 处）；
  第 6 部分与附录 F 顶部各加一个 ⚠ 块，写明「已修正=文件名 / 未修正=流程语义」，并声明
  冲突时以 skills 为准（依据 project-bootstrap「phase procedure lives in skills, not in this file」）。
- **遗留待决（未动）**：WORKFLOW.md 第 6 部分的流程本身仍是 v3 语义——无 Route Declaration、
  无 `NORTH_STAR.md`、无 `backlog.md`；附录 F 的小工程 CLAUDE.md 模板已被 `templates/CLAUDE.md`
  完全取代。该节是否保留 / 如何对齐，属产品决策，未替用户定。

### GREEN：project-bootstrap Step 3 的 hook 模板在 Windows 上有两个必须适配的点

- **`-m` 歧义**：heavy-test hook 模板的 `<SAFE_FILTER_REGEX>` 对 pytest 栈填 `\s-k\s` 类正则时，
  若一并放行 `-m`，会被 `python -m pytest` 里属于 **Python 的模块参数** `-m` 命中——该 hook 对
  每一条裸跑命令都放行，静默失效。修法：只检查 `pytest` 之后的参数尾串。
- **matcher 只写 `Bash` 会漏**：本机主 shell 是 PowerShell，测试命令走 PowerShell 工具时
  `"matcher": "Bash"` 不触发。改为 `"matcher": "Bash|PowerShell"`。
- 两点均经 17 条 echo 用例验证（含 `-m "not heavy"` / `-k` / 逃生变量 bash 与 pwsh 两种写法 /
  非测试命令），17/17 通过。
- **已回写进附录 G**（2026-08-09 同日）：settings.json 配置段 matcher 改 `Bash|PowerShell` 并加注；
  `<SAFE_FILTER_REGEX>` 说明改为「只匹配 runner 名之后的尾串」；模板脚本本体加入 runner-name
  split（复用 `<TEST_CMD_REGEX>` 作切分点，保持三个占位符）；验证用例从四个扩到五个，
  Test 5 专测 wrapper 短参数陷阱且要求用「日常真正敲的那条命令」；填充示例补 Python/pytest 一组。
- **回写时新发现的第三个坑**：模板复用 `<TEST_CMD_REGEX>` 做 `-split` 切分点，该正则**必须用
  非捕获组** `(?:...)`——PowerShell 的 `-split` 会把捕获组内容塞进结果数组，导致 `[1]` 拿到的是
  捕获文本而非参数尾串。实测：`'x npm run test --testNamePattern y' -split '\bnpm\s+(test|run\s+test)\b',2`
  的 `[1]` = `'run test'`；换成 `(?:...)` 后 `[1]` = `' --testNamePattern y'`。已写入模板 CAUTION 段。

### 附带发现：Opus 注入 wrapper 静默失效（已随用户决定整体移除）

- 2026-07-20 装的 `$PROFILE` wrapper 正则为 `^opus$|opus-4-8`，用户升级默认模型到
  `claude-opus-5[1m]` 后匹配不上；且三个 `settings.json` 均无 `model` 字段、
  `$assumeOpusDefault = $false`，导致裸跑 `claude` 一直未注入。**从 07-20 到 08-09 期间
  所有「以为注入了」的会话实际都没注入**，且无任何可见症状。
- 用户判定注入机制在 Opus 5 后已不需要，wrapper 整体删除（备份
  `Microsoft.PowerShell_profile.ps1.bak-2026-08-09`）。project-bootstrap Step 4 相应作废。
- **教训**：把版本号硬编码进匹配条件的自动化，失效时是静默的。若将来再引入同类机制，
  必须带一条「注入是否生效」的可观察输出。

## 2026-07-09 — v4.1 二测（finance_tool，第二个 change 归档后）

### 用户澄清设计意图：Verify/Polish 是判断项不是必走项，但「未起」必须归档时主动汇报

- **观察**：add-research-report 归档时未跑 /opsx:verify 与 Polish（5.7.1/5.7.2），归档汇报也未说明
  「未起及原因」；用户追问后才对照出实质覆盖矩阵（5.6.1 被 R2 spec reviewer 的 Requirement 覆盖表
  吸收、5.6.2 被契约端到端实跑覆盖、5.7 部分被 findings 驱动的 remediation 覆盖）。
- **用户原话**：「这个verify和polish的流程，也不是说每个change都死板的必走，我在设计这个change-loop
  的skill时也说是希望ai根据任务和状态等自行判断是否要起verify和polish的流程，需要起就直接起，如果
  没有起，在归档后要告诉我一声并说明不需要起的原因。change-loop的skill我们不能在做加法，也应该根据
  实际和真正的便利性，合理的做减法」
- **修复（减法式）**：不加新块、不加新声明格式——只扩写 Step 4 evidence bundle 既有条目
  「Anything skipped or deferred, stated plainly」，点名 §5.6 Verify / §5.7 Polish 为 judgment call：
  需要则直接起，跳过则归档汇报带「未起 + 原因」。

## 2026-07-08 — v4.1 二测（finance_tool，第二个 change propose 前）

### 用户发现：change-loop skill 丢失了 WORKFLOW.md §5.3 的 pre-spec Explore 声明

- **RED（用户原话）**：「一般在进propose前，不是应该判断是否过一轮explore吗，我看上一个change你也没问，是我的这个工作流skill没有写明这一点，还是你已经默认判断这个change到这里已经不需要走explore了？」
- **根因**：v4.1 重写 change-loop 时，§5.3 的显式 Explore 声明被 Route Declaration 的 `Explored:` 行吸收——但两个检查点时机不同：`Explored:` 在 route 前（brainstorm 之前），§5.3 在 brainstorm 之后、spec 之前。brainstorm 可能冒出新依赖/新代码面，合并后没有形式化触发器强制回头再看。实证：add-data-access 含新外部依赖，按 §5.3 判据应答「需要」，其重型 vendor 调研在功能上覆盖了 explore，但声明形式未走，用户无法看到判断发生过。
- **修复**：change-loop skill 补「Pre-spec explore declaration」轻量一行式（needed / not needed + 理由，三触发判据沿用 §5.3），置于 Mode 段之后；Red flags 增补一条。不恢复独立阶段。

## 2026-07-07 — v4.0 首测（Opus 会话，真实新项目立项）→ v4.1

### 用户报告的 8 条发现 → 修复对照

| # | 首测发现 | 根因 | v4.1 修复 |
|---|---|---|---|
| 1 | 部署全手动（复制 skills、手配 hooks） | 立项/部署无 owner——GUIDE §4 是给人的文档，违反自家约束下沉原则 | 新增 `project-bootstrap` skill：AI 执行、人确认 |
| 2 | NORTH_STAR/CLAUDE.md 立项前人填不出 | 部署顺序颠倒：先填模板后 brainstorm | 顺序反转：brainstorm → AI 回填 → 人逐行确认 |
| 3 | heavy-test hook 立项前无法决策 | 同 #2（stack 未定，模板三个空无解） | hooks 移到 bootstrap Step 3（brainstorm 之后），步骤可重入、可回补 |
| 4 | 立项讨论不主动调 superpowers:brainstorming | 立项时项目 CLAUDE.md 尚不存在，无触发路径 | bootstrap Step 1 显式 REQUIRED SUB-SKILL；description 含中文触发词（立项/新项目） |
| 5 | 立项完成后不主动触发 change-loop | description 只覆盖"starting a change"，漏掉"立项→实现"交接时刻 | change-loop description 增补交接与 backlog 触发；bootstrap Step 5 以"下一个动作是 change-loop"收尾 |
| 6 | 跳步：直接 propose，无 Mode 判断、无 explore | 路由输出是散文，可只说一半（结构缺失型失败，per writing-skills Match-the-Form）；且路由表 Process 列把 R2 写成 "Full propose → loop"，把 propose 误导成路由后的下一步、短路了 Mode 判断（追问 #Q1 确认：R2≠Mode B——新外部依赖型 R2 从定义上过不了谓词 2，多数 R2 应为 Mode A） | Route Declaration 四行必填块 + Process 列显式插入 Mode 步骤 + Mode↔Next 绑定（Mode A + Next: propose = 自相矛盾）+ `warn-route-before-opsx` hook（harness 兜底） |
| 7 | OPUS-SYSTEM.md 全程未注入 | 注入依赖人手动执行命令（记忆型约束）；追问 #Q2：独立 `opus` 别名也会被「直接敲 claude、默认模型已是 Opus」的启动习惯绕过 | 模型感知 `claude` wrapper 写入 `$PROFILE`（解析 --model → env → settings 三级，命中 Opus 才注入），注入自动化且不依赖启动习惯 |
| 8 | toolchain-refresh / value-review 未触发 | value-review：未达触发条件（正常，非缺陷）；toolchain-refresh：bootstrap 触发点无人执行，且不覆盖工具包自身 | bootstrap Step 5 显式调用；toolchain-refresh 增加工具包自更新步骤 |

### 同批排查发现的潜在问题（用户未报，已修）

- **引用不可解析**：项目会话里 `dispatch-prompt` / "WORKFLOW.md 附录 G/§5.8" 无处解析（clone 路径没有任何记录）→ dispatch-prompt.md 移入 change-loop skill 随部署走；CLAUDE.md 模板加 Toolkit 行；clone 路径落 `~/.claude/my-work-skill.toolkit-path`。
- **双权威**：OPUS-SYSTEM.md Working loop 自带一套粗粒度路由，Opus 可能照它走而不调 change-loop → 加 authority 让渡行。
- **skills 部署副本永不自更新**：toolchain-refresh 只更新插件不更新工具包自身 → Update 步骤增补。
- **settings.json 覆盖风险**：AI 配 hooks 时整文件覆盖会杀掉其他工具（如 claude-mem）的 hooks → bootstrap 明确 MERGE 纪律。
- **保鲜兜底 hook 只存在于文档**：`warn-toolchain-stale` 写在 toolchain-refresh 里但从未部署 → bootstrap 默认部署。
- **实测记录无落点**（本文件的由来）：README 要求「先有失败证据再改 skill」但没说证据记在哪；首测记录被权宜塞进 GUIDE §8 → 建本文件，README 修改约定补落点。

### 当日验证证据（GREEN 微测，近似——真实证据待下个项目）

- **触发微测**（subagent，3 场景）：空仓立项 → project-bootstrap ✓；有 NORTH_STAR 项目 backlog 取项 → change-loop ✓；v3 项目迁移 → project-bootstrap ✓。
- **防跳步微测**（subagent 复现首测失败场景「立项刚结束，开始第一个 change」，2 遍）：两遍均先只读探索 → 完整四行声明块 → Mode A 判断（逐条核对三个白名单谓词）→ Next 指向 brainstorm 而非 propose。
- **hook 脚本实跑**（5 用例）：opsx:propose 触发提醒 / change-loop 静默 / 40 天 stale 告警 / 新鲜文件静默 / 缺文件基线提示，全过。
- **`claude` wrapper 实跑**（5 用例，本机真实 settings）：显式 `--model opus` 注入 / 全名 `claude-opus-4-8` 注入 / 无参回落 settings（当时为 fable → 正确不注入）/ 环境变量优先于 settings / 显式 fable 覆盖 opus 环境变量，全过。

### 后续规则

- 若 v4.1 复测中 Route Declaration 块仍被跳过 → 按约束下沉原则升级为硬 hook（block 而非 warn）。
- GREEN 观察清单见 GUIDE §8（含 Mode↔Next 自洽率、路由分布、wrapper 行为学证据等本轮新增项）。

涉及文件：新增 skills/project-bootstrap/、FIELD-LOG.md；改 skills/change-loop/SKILL.md、skills/toolchain-refresh/SKILL.md、templates/CLAUDE.md、templates/NORTH_STAR.md、OPUS-SYSTEM.md、GUIDE.md、README.md、quickstart.html；templates/dispatch-prompt.md → skills/change-loop/dispatch-prompt.md。
