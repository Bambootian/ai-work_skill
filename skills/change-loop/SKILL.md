---
name: change-loop
description: Use when starting any piece of project work — feature, bugfix, refactor, a delivery or package, an exploration / measurement, or the first change after project bootstrap / 立项 — in a project using this workflow (the project CLAUDE.md has a North Star section or mandates route declaration). Invoke BEFORE any spec writing, solution brainstorming, or code; also when picking an item from backlog.md, before sending anything to outsiders or starting a paid / long real run (the check trigger table lives here), when the mainline is waiting on an external event (waiting-period work), and when resuming in-progress work after a session break or context compaction.
---

# Change Loop

每件工作先分清两件互不决定的事：**纸面工作量**（立不立卡、卡写多厚，§1）和**检查**（只看 §4 的触发表）。
人是船长：只定方向、钱、时间、找谁；其余由你决定并推进，决定在里程碑汇总里给人否决。立了卡的工作是一个有契约、
有预算、明确出口的循环：绿进绿出，逐 task commit。

## 1. Route（任何 spec / 代码之前）

先查回顾触发（value-review 的 description；读最近一份汇总 ⑤ 的信号行；本主线步已归档的卡数到了预估的 2 倍也算命中）。
读过要动的代码与对应的能力主 spec
（`<specs dir>/<cap>/spec.md`，按 Requirement 名 / Decision ID 定位）再路由——爆炸半径在代码里。

- **R0 直办**：一次会话能做完、没替人做难撤回的决定、没改长期契约（接口、数据格式、预登记口径；非代码工程里已定稿的
  大纲、口径、体例、台账结构）。给主 spec 里已有的 Requirement 补一条规则或场景、没动这几样的，不算改契约：照样直办，
  先改 spec 再改代码。不立卡、不写 backlog——打包、出一份文档、整理产物、修补刚交付的东西都在这里，是主线步也
  只打勾。开工前一句 verify 命令与期望，自审 diff；做完一句话说做了什么、怎么确认的。提交信息以 `deliver:` 开头，里程碑汇总
  靠它列出交付物。直办碰到触发表（§4）照样查：不为此立卡，第几行、为哪件事写在这次 `deliver:` 提交的正文里。
- **探索**：要的是一个答案（测量、对比、试样、选型）。一页卡，契约只写三行：想知道什么（Outcome）、最多花多少（Budget）、
  到哪止损（Exit）。「此路不通」是合格结果。探索留下的脚本和阈值是一次性的，要长期用就按建造重新落地。
- **R1 / R2 建造**：增加或改变以后还要依赖的东西，完整的卡（§2）。R1 = 单 capability、无新架构决策 / 外部依赖；R2 = 新
  capability、跨模块或新外部依赖。都不等人批准。
- **R3 方向**：动 North Star、板块终态 / 判据、主线段，或花费超项目参数 → 方向交人定；反方是否先派按 value-review 触发表
  （大投入前 / 机械信号，同一板块 ≤1 轮），派了就把并排表一起交人；再按 R2 走。只动 ARCHITECTURE 决策或数据契约不是 R3：
  按 R2 走，你定并写失效前提。

**拿不准就从轻**，并在汇报里说一声走的是哪种；中途升级要声明。**一张卡 = 一个人看得见的结果**：不按代码片切、不按决定
条数切；结果没变的修补、返工、补交付记在原卡（已归档的追加在归档卡末尾，或走直办），不另立卡。卡就是以前的 change
（同一个 `change.md`），只是大得多：以前十几个 change 才做成的一块（「库能用了」「第二段能开跑了」）现在是一张卡，
为它写的功能、材料、脚本都是这张卡的 task，不各自成卡。立卡前先问：这是一个新的看得见的结果，还是某个在途或已交付
结果的一部分？是后者就并进那张卡，或直办。几件事一起排时**逐件路由**，路由之前不预告「都立卡」。

路由时对一下本目录的能力表 `capabilities.md`（客户端自带的定时、多代理、深推理，什么信号下值得开）：命中了才在路由
汇报末尾提一条 `建议启用：`，连同写好的提示词，由人照发或改了再发；没命中不写，也不为此停下。

立卡的（探索、R1+）写两行在 change 文件头部，第三行记 `BASE: <当时 HEAD 短 hash>`——spec diff / WITHDRAWN / 归档后复原
都以它为基线；路由两行与 Loop Contract 成文即 docs-commit：

```
Route: 探索 | R<1-3> — <一行理由>
主线: 第 N 步 <change-id> | 第 N 步前置（只读测量 / enabling） | 支线（来源）| 等待期活
```

**卡的形状只有一种：一个 change 一个文件**（`templates/change.md`，目录可放旁文件；照模板写，不照归档里的旧卡抄——
旧卡带着旧规则的任务和出口）。有能力主 spec 的项目：
`<changes dir>/<id>/change.md`（既有项目 `openspec/changes/`，新项目 `docs/changes/`），契约改动直接改主 spec（§2）；
无主 spec 的小项目：根 `SPEC.md`，收尾移入 `docs/changes/<id>.md`。

不在 backlog 主线段里的一律支线。板块、终态、判据、主线段增删归人；板块内步骤的拆分、排序、插入由你做，写在 `主线:` 行
并列入汇总，拆的时候给每步写一个预估卡数（backlog 主线行）。任何时候觉得当前步在白做或主线错了，当场一行说出来，不必
等回顾。brainstorm 只在立项与 R3。路由时用要动的路径、模块名、主线步、change-id grep backlog 支线与 `docs/watchlist.md`，
命中的条目列一行；没命中不写。

## 2. 契约（立卡的）

**Loop Contract 写在 change 文件头部**（接口：`## Loop Contract` / `## Tasks` / `## Close` 三个段名与 `Decided:` 行；
其余段按模板，可增删）：

```markdown
## Loop Contract
- Outcome: <做完后谁能观察到什么不同——操作者还是 North Star 用户，注明；不用代号>
- Verify: <具名命令 + 期望输出。"测试通过"四个字无效；写改动路径上的测试，全套不当例行项（§3）>
- Budget: <max 天数>
- Exit: DONE（Verify 全绿 + Outcome 落地；卡内到点的检查没跑成 → DONE-ungated）
      | BLOCKED（blockers 附后，升级给人）| SPLIT（超预算或复合任务 → 提拆分方案）
- Decided: <可选；你替人定的事，一句一条；难撤回（改数据契约 / 改配置身份使历史读数失效 / 已外发 / 已花钱）标 ⚠>
- Checks: <只写事件就发生在本卡里的检查：触发表第几行 — 为哪个事件；一行一条；事件在卡外的不写这里（§4）；没有写「无」>
```

**能力契约就地改**：spec 只写契约（接口 / 数据格式 / 预登记口径 / 红线）与 WHEN/THEN scenario，过程进 commit 与归档。
动契约的 change 直接改 `<specs dir>/<cap>/spec.md` 的 Requirement / Scenario；新能力新建 spec.md（四段骨架见
project-bootstrap Step 2，Purpose 不留占位）。决策写进 Architectural Decisions：为什么 + **Fails when** + `*Source: change <id> (<date>)*`，
只写一次；被推翻的旧决策首行改 `*Superseded by <ID>, see change <id>*`。change 文件的「Spec 改动」只列清单（一行一条），差异就是
git diff：`git diff <BASE> -- <清单里的 spec 文件>`，BASE 读 change 文件头部那一行。在途期主 spec 写的是意图：在途 change 由
`ls <changes dir>/*/change.md` 列出，其「Spec 改动」就是在途 Requirement；并行 change 必须各占一个 worktree，否则同分支
就地改是静默覆盖。小项目（无主 spec）：「Spec 改动」写「无」，Decisions 不打 ★，Close ② ⑤ 跳过；归档与下一次路由不同一 commit。

**问人只有四类**：方向（需求意图与边界、North Star、板块终态 / 判据、主线段）、钱（超项目参数的花费、新付费渠道首次）、
时间（排期、预算延长）、找谁 / 对外不可逆（外发、公开、删数据）。其余你定并记 `Decided:`；答案取决于真跑结果的题，
先用默认值跑完再定。

**决定进账本，硬线指得到账本**：决定账本是 `docs/decisions.md`（项目已有带编号的账本就用那一本，沿用它的编号方式）。
每条带编号、标清谁定的（人 / AI）。人或专家给的裁定、要求、硬线——不管属不属于四类——当场**逐字**记一条：原话、谁、日期。
账本里 v7.1 之前没标谁定的旧条目，一律按人定的对待。你定的每条
`Decided:` 也记一条（AI 定：一句 + 理由 + 什么情况下失效），`Decided:` 行里写编号；架构决策照旧写在主 spec 的
Architectural Decisions，那里的 ID 就是它的编号。写进契约、配置、检查脚本的硬线（上限、只能、必须）要带账本编号。
**指不到编号的一律当 AI 的默认做法**：卡住内容或质量时不必请示就可以放宽，记一条并当场告诉人；指到的是人定的那条，
就不能自己放宽。说「专家要求」「按您说的」，必须指得到一条标为人定的。

**Spec 自检**（成文后、进循环前）：按内容判定，命中下列信号才派，并写进 `Checks:`——新数据契约或架构决策、预登记口径
（触发表第 4 行）、要花真钱真跑（第 2 行）。工具是 fresh-context spec critic（`dispatch-prompt.md`），输入 = change 文件 +
上面那条 spec diff + 代码只读；收敛按 §4 的四条。冲突项与「最不放心处」由你裁定并记 `Decided:`。发现 ≠ 新 change：范围内
改 spec，超范围进 backlog 支线一行。进循环前派不出去（额度、工具不可用）就不补派：代码写完之后它和实现评审是同一件事。

## 3. 内环（自治）

每 task：读 scenario → 实现（有运行时行为的改动配相称的测试，顺序不规定）→ 绿 → 自审 diff → commit → 勾 change 文件
的 Tasks → 下一个。task 之间不请示，只报进度。

- **绿 = 改动路径上的测试绿**（改到哪测到哪）。全套只在四个时候跑：真跑之前、部署到运行环境之前、对外交付之前、
  会话收尾交接之前（本会话动过代码才跑，跑一次，输出落文件只看结尾）。不写进每张卡的 Verify 当例行项。
- **只在绿提交**；最后一个绿 commit 是回退锚点。坏树收尾：`git reset --hard` 回锚点 → 失败注记（task id + tried /
  observed / hypothesis）append 进 change 文件「注记」→ 立即 docs-commit → 换思路或 BLOCKED。fix-forward 仅限迭代内。
- **每次失败尝试都记注记**：对话记忆不跨会话，文件跨。同一错误重复出现即换思路或 BLOCKED，不换说法重试
  （两种不同的修法都没修掉：对能力表 D 行）；
  诊断出复合任务 → 拆分（spec 范围内自治改 Tasks；动 spec / 范围 / 预算 = SPLIT，停下交人；子 change 抄父的 BASE 行、继承「Spec 改动」行，Source 保留父 id）。
- 订正追加到相关归档末尾或 `docs/notes/` 一行，不进 backlog；无所属 change 的技术决定进决定账本一条（AI 定）。

## 4. 检查：只看触发表

**全部的重检查都在这张表里，和走哪条路、立没立卡无关**（用探索脚本出给专家的东西，第 1 行照样触发）。项目 CLAUDE.md
「对外与花钱关口」段写明第 1、2 行在这个项目里具体指什么。

| # | 什么时候 | 做什么 |
|---|---|---|
| 1 | 东西要发给外人、要公开 | 发前三查：引用别人的话指得到原话；包里写的命令真跑过；数字对得回来源。对外文字请一个没看过过程的读者读一遍。然后等人点头 |
| 2 | 要花真钱、长时间占云机、大额度 | 对「这次真跑会走到的代码」自上次检查以来的累计改动做一次独立评审，别家模型优先；先小规模演练；报预计花费，等人点头 |
| 3 | 会悄悄错的东西（数字、名单、身份、分类、引用、统计口径）第一次被真用之前：拿真数据跑、进交付物、或有人要据此做决定（包括人自己据此花钱） | 对自上次评审以来的累计改动（代码或文稿）做一次独立评审，要求给近邻输入；**按结果评审，不按片评审**，改动太大就按模块分开各送一次。变异测试只在评审点名「这个测试可能不会红」时做 |
| 4 | 改以后还要依赖的约定（接口、数据格式、预登记口径；非代码工程里已定稿的大纲、口径、体例） | 先改约定本身，再改依赖它的东西；决定只写一次，带「什么情况下失效」 |
| 5 | 大投入之前，或机械信号亮了（细则在 value-review） | 位置隔离的方向反方，并排表交人 |
| 6 | 验收标准是「看着对不对」（图、版式、文风、可读性） | 尽早给人看样本；AI 评分只用来找问题，不当门槛 |

不在表里的：直接做，一句话说清做了什么、怎么确认的。

**检查挂在事件上，不挂在卡上。** 卡的 Verify 绿了、Outcome 落地就收，不等评审；评审不写成卡的 task。事件还没到的
（几天后的真跑、交付、第一次真用），收卡时在 backlog Now「悬而未决」记一行
`欠检查：<事件> 之前｜第 n 行｜<范围：路径或模块>｜<盯什么，一句>`。事件到了，对那个范围自上次评审以来的累计改动评
一次，评完销行——几张卡落在同一个事件上是**一次**评审（太大按模块分开送），不是每卡一次。只有事件就发生在卡里
（这张卡自己要真跑、要外发、要改约定）才在卡里查，写进 `Checks:`。

**凡是跑评审，都按这四条收敛：**

- **先说为哪件事**：要跑重检查，先在 `Checks:`（直办：`deliver:` 提交的正文）写出是触发表第几行、为哪个已经到眼前的
  事件（哪次真跑、哪次外发、哪份交付）；说不出具体事件就不跑——「这块会悄悄错」是性质，不是事件。不跑不需要写理由。
- **必修只限**：会让结论、名单、放行算错的；与人的原话矛盾的；数字或引用错的；丢数据、越权、崩溃的——并且说得出怎么
  触发。其余记「已知限度」，不修。
- **最多送审两轮**。两轮后还剩的：说得出触发路径的照修，用针对性测试自证，不再送审；其余记已知限度。由你定，难撤回的
  记 `Decided:` 打 ⚠。
- **返工只重跑被改动路径覆盖的检查。**

**评审记录按范围记，写在提交里**：每轮评审回来，在紧接着的那次提交（修复提交、接手段的 docs-commit，直办就是那次
`deliver:` 提交）正文里写一行 `Reviewed: <评审看到的短 hash>｜<范围：路径或模块>｜第 n 行｜第 k 轮｜必修 <n>、已知限度 <n>`。
累计改动的基线按范围找：`git log --grep='^Reviewed:' --format=%b | grep '^Reviewed:'` 里**范围盖住这次要评的范围**的最近
一条，才是这次的基线——记录的是子目录而这次评上级目录，只有那个子目录算评过。**没被任何记录盖住的部分评现状全文，
不按 diff**。第二轮只看修复，它的记录沿用第一轮的 hash：基线只由看过整个范围的那一轮推进。
同族模型顶上的那一轮（能力表 E 行）只写 `Reviewed-same-family:`、不写 `Reviewed:`：它不推进基线，别家模型恢复后从
上一条 `Reviewed:` 补评。
评审是 fresh-context 的：只给 diff（代码或文稿）+ change 文件 + 同一条 spec diff + 标准，不给
产生它的推理过程——就地删掉的 scenario 是 diff 里的 `-` 行，要有人看。别家模型用工具包的共用运行器
`<toolkit>/tools/codex_review.py`（toolkit 路径读 `~/.claude/my-work-skill.toolkit-path`），不往项目里抄副本。

**Subagents（单层扁平扇出）**：subagent 看不到你的任何上下文——项目硬规则、测试命令纪律、本 change 契约，按本目录
`dispatch-prompt.md` 的槽位**逐字重述**，每次都是。**禁止 subagent 再派 agent。** 高噪音工作（全量测试日志、构建考古）
隔离到 subagent，只回 ≤2k token 摘要。派 reviewer / critic / 方向反方 / 隔离 subagent 是常设授权（项目 CLAUDE.md Hard
Rules）——不请示；派不出去 → 报原因、标 ungated，**不在本会话 inline 替代：评审的定义是 fresh-context**。多 reviewer
结论冲突由你裁定并记 `Decided:`；属四类的交人。

## 5. Close（立卡的；五步一个 commit `archive(<id>): …`）

① Close 段 append：每条 Verify 命令的真实输出（不概述、不「应该过」）、Outcome 一行、`Checks:` 结果行（卡内跑了第几行、各评了
哪个范围、送了几轮、必修与已知限度条数——抄各轮的 `Reviewed:` 行；到点没跑成写原因；事件在卡外的写「欠检查已记 Now」）、
Decided 聚合（带账本编号）、出口态 DONE / DONE-ungated / BLOCKED / SPLIT（卡内到点的检查没跑成只能 DONE-ungated；事件在
卡外的不降级、不拖着卡不收）。探索卡只写：答案或「此路不通」、花了多少、留下什么；有了答案就是 DONE，「此路不通」也是。
② 核主 spec：本 change 的决策都带 Source、被推翻的已 Superseded、新 spec 的 Purpose 非占位。
③ 归档（DONE / DONE-ungated / SPLIT 父 / WITHDRAWN；**BLOCKED 不归档**，留在 `<changes dir>` 就是在途标记）：`git add` 旁文件
→ `git mv <changes dir>/<id> <changes dir>/archive/<date>-<id>` → `git add <changes dir>/archive/<date>-<id>`（Close 段也进
commit）→ `test ! -d <changes dir>/<id>`；小项目 `SPEC.md` 移入 `docs/changes/<id>.md`。WITHDRAWN：先 `git log --oneline
<BASE>.. -- <spec 文件>` 确认只有本 change 的 commit，再 `git diff <BASE> -- <spec 文件> | git apply -R`；有别人的 commit 则
`git checkout -p` 逐 hunk 撤；change 文件写 WITHDRAWN 段后归档。
④ backlog：主线步 DONE 才打勾（DONE-ungated 补跑检查后打勾）；支线完成即删行；Now 整段覆盖，覆盖前先读旧 Now，悬而
未决只能核销或结转；事件在卡外的检查在这里记「欠检查」一行（§4）。留给未来的条件优先写到它会被读到的地方（要动的文件头 / Verify 断言 / spec Requirement 下一行），
放不下才进 `docs/watchlist.md` 并带触发；写前 grep 旧条目，重复 / 矛盾则合并。
⑤ 可选 lint：`grep -L '#### Scenario' <specs dir>/*/spec.md` 应为空。
归档后复原本 change 改了哪些契约：`git diff <BASE>..<archive commit> -- <清单文件>`（BASE 读归档 change.md 头部）。
在途的旧卡（头部是 `Critic:` / `Gate:` 两行）按旧格式收尾：头部写了要跑的评审照跑（收敛按 §4 四条），写了免的照免。

## 6. 断点与交接

**下一步清楚、又不属于人要定的事，就接着做**，不停下来等一句「继续」。只在这几种情况结束这一轮：碰到人要定的四类事；
触发表第 1、2 行等人点头；启动了一跑几天的任务（交代清楚做了什么、预计多久、怎么查）；BLOCKED 或 SPLIT；
上下文到线（下一段）。
本轮等得起的（几分钟到一两个小时）自己监视着等；给人看了样本（第 6 行），不依赖答复的部分接着做。

**要停下去等、或写交接时下一步是等，对一下能力表**（本目录 `capabilities.md` A 行）：命中了就在收尾汇报末尾提一条，
连同写好的定时现查提示词；人发了它就不用定时来问，人不发，照旧由人来问。要人在新会话里发的（到线之后命中的任何
一行也是），不在本会话启用，提示词同时放进接手段的「没敲定的」，不写进「下一步」（能力表规则 11）。归人定的事跨过
一次交接还没答的，下次人在场时用提问工具成批问（能力表「直接用的」）。

**上下文到线就找停点交接**（用户 2026-12-10）。线是 50 万 token（1M 窗口的一半）；你看不到自己的用量，由机器级钩子在
每次 `git commit` 之后、以及每次有话进来时（人发话、定时唤醒、后台任务回报）量，过线就给一句提醒，以它为准。收到后先判断此刻适不适合停：工作已提交、手上没有做到一半的事 →
把交接补成完整的一份并提交，结束这一轮，请人换新会话。不适合（task 做到一半、坏树、后台任务马上回来）→ 只往前推到
最近的安全点，再交接、停下。**往前推的这一段只为找到安全停点**：不开新 task 组、不开新卡、不接新事。本会话动过代码的，
交接前跑一次全套（§3）。

**每到自然断点**（task 组结束、检查回来、长跑启动前）**把 change 文件的「接手」段整段写新并提交，然后接着做。**
人随时可能换会话，不会每次专门交代；人说要换时再补一次完整的。接手段三块：做到哪｜下一步｜没敲定的。**没敲定的就
写成没敲定**，带当前倾向和理由，不写成决定；已经定的写明谁定的，人定的带原话与日期。同样的分法用在里程碑汇总和
subagent 回报上。backlog Now 只在主线位置变了（开卡、收卡、换步）时改，在途的细节以接手段为准；没有在途卡时交接写在 Now。

恢复：`git status` 先行——未提交改动 = 中断迭代：注记能说清就收完该迭代，否则 reset 回锚点；再读 change 文件的接手段
与 backlog Now，≤2 行报告，直接继续。自动压缩只是兜底：一旦发生，以文件为准；摘要里有、文件里没有的判断一律当未定，
先核再用。

人在会话里对工作流的抱怨（太慢、太重、不该问、不该停……）当场逐字存进知识库，不等汇总；没有知识库就追加到
`docs/notes/toolkit-feedback.md`。

**等待期**：Now 下一步为「等 <外部事件>」且无可路由主线步时不停机：做只读或只写隔离区（`docs/notes/`、项目 CLAUDE.md
Stack 声明的探针目录、独立 worktree）的活——探针 / 测量 / 裸模型对照（不花钱，或按项目参数）、热存储到期审（只产清单，
移出在里程碑汇总时执行）、`工具包:` 候选行。产物与候选行写 `docs/notes/<date>-waiting.md`；Now 只改「等待期活」那一句，
其余主线文件、共享数据、热文档（含在途 change 改过的主 spec 段）不碰；做完进下次里程碑汇总，不单独报告。
