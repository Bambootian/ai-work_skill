# my-work-skill

AI 工程开发工作流 v7.2：契约内核 + 主线锚定 + 船长模型（人只定方向 / 钱 / 时间 / 找谁，AI 决定其余并
在里程碑汇总里给人否决；方向层 fresh-context 反方；热存储到期）+ 自家 change 形态（一个 change 一个
`change.md`，能力主 spec 在 change 内就地改，差异 = git diff，归档 = git mv；不再依赖 OpenSpec 或 superpowers）
+ 检查跟着事件走（重检查只在触发表六行上，和立不立卡无关；成本由读数脚本量）
+ 2026 frontier class 模型适配（能力下限 Opus 5）。v7.1 是 v8 设计（`docs/specs/2026-12-09-v8-event-triggered-design.md`）
的第一步，只改规则；v7.2 是它上线第一天暴露的三处修补（FIELD-LOG 2026-12-10）；第二步（文件布局与三端）是 v8.0。设计契约：`docs/specs/2026-08-14-v5-subtraction-design.md`（v5）、
`docs/specs/2026-09-08-v5.1-mainline-anchoring-design.md`（v5.1）、`docs/specs/2026-10-15-v6-captain-model-design.md`（v6.0）、
`docs/specs/2026-10-15-v7-change-form-design.md`（v7.0）；证据与反方并排记录在 `docs/evidence/2026-10-14-workflow-review/`；
v5.2–v5.5 无独立 spec，记录见 `FIELD-LOG.md` 2026-09-11。

## 目录结构约定

```
my-work-skill/
├── README.md                # 本文件：结构与修改约定
├── GUIDE.md                 # 使用指南：设计原理、循环速查、决策记录、排查要点、版本对照、内容归属表
├── FIELD-LOG.md             # 实测日志（append-only）：RED/GREEN 证据链 + ablation 台账
├── LICENSE                  # MIT
├── VERSION                  # 发版版本（= tag）；bootstrap 写进项目 Toolkit 行与机器标记文件，Session Start 比对
├── docs/specs/              # 设计契约
├── docs/plans/              # 实现计划
├── docs/evidence/           # 回顾记录与反方并排文档（原始数据在各自 raw/，gitignored）
├── docs/overview.html       # 工作流全景图网页（展示介绍用）：三层循环、船长模型、全流程与 Change Loop 细分
├── hooks/                   # hook 脚本源码 + README（原则、注册片段、heavy-test Day-1 四问、echo 用例）；context-line 是机器级的
├── tools/                   # 留在 clone 里的两个脚本：readout.py（成本读数，只计数）、codex_review.py（共用的 Codex 只读评审运行器）
├── skills/                  # 由 project-bootstrap 部署到 ~/.claude/skills/
│   ├── project-bootstrap/   # 部署 + 立项：装 skills、brainstorm、回填、hooks、迁移
│   ├── change-loop/         # 核心：路由（直办 / 探索 / 建造）+ 契约循环 + 检查触发表（含 dispatch-prompt.md：派发 / reviewer / spec critic / 方向反方；capabilities.md：能力表）
│   └── value-review/        # 里程碑汇总（写给人，含成本读数与减法）+ project review（板块收官）+ 方向反方的触发与并排表
└── templates/
    ├── CLAUDE.md            # 项目模板（含 North Star 段、对外与花钱关口、常设授权）
    ├── backlog.md           # 索引式 backlog：Now / 主线 / 支线 / Done
    └── change.md            # 一个 change 一个文件：路由两行 + BASE / Loop Contract（含 Checks）/ Why / Non-goals / Spec 改动 / Decisions / Scenarios / 流程 / Tasks / 接手 / 注记 / Close
```

## 修改约定

- 改流程先改本仓库文档，再改各项目实践（约束先行）。
- skills 修改先有证据再改正文：证据落 `FIELD-LOG.md`（append-only）——运行时失败、
  使用投票、官方指导均为合法证据形态；改后补验证对照。
- 循环机制的数值与判据唯一权威在 `skills/change-loop` 与 `skills/value-review`；GUIDE 等处速查冲突以 skill 为准。
- 新经验进 GUIDE.md 与 skills，实测证据进 FIELD-LOG.md；hook 脚本只改 `hooks/`，改完跑其 README 的 echo 用例。
  WORKFLOW.md v3.6 已退役（v5.2），原文见 tag v5.1。
- skill 正文不放评估位 / 观察位（部署的是静态副本，没人会删）。观察不写成等人回填的文字（v6、v7 的观察项全部
  到期未填）：发版前后各跑一次 `tools/readout.py`，对照表进 FIELD-LOG；台账里的复发信号尽量写成脚本数得出的。
- 改 skill 正文前，先 grep 各部署项目 `retros/` 最近两份汇总的 `工具包:` 行——那是项目 session 留给工具包的
  RED 候选（项目 session 不读本仓库，回路是工具包侧主动取）。
- 每加一条约束先答四问（GUIDE §1）：替换掉了什么、热存储净减多少、防哪种失败、近几周在当前模型上出现过吗。
- 模型下限 Opus 5：不为更弱模型加约束，不为特定模型建特调层。
- 发版：改 `VERSION`、README 版本表、GUIDE §5 对照表，tag 同名；动到 GUIDE §5 接口表里的东西 = major。

## 部署

对项目说「立项」或「部署工作流」→ `project-bootstrap` 接管。
冷启动（机器无任何 skill）：clone 本仓库 → 让 AI 读 `skills/project-bootstrap/SKILL.md` 照做。

## 版本

| tag | 日期 | 内容 |
|---|---|---|
| v7.3 | 2026-12-11 | 能力挂在信号上：新增能力表（`skills/change-loop/capabilities.md`）——客户端自带的定时现查、做到判据成立、固定分工的并行、要商量的并行、打破再修、同族评审顶上，各有看得见的信号；命中才提一条 `建议启用：`，带原因、代价和写好的提示词，人照发就是批准，没命中不写；防滥提与防漏提的规则各一组；到线提醒与读数脚本配套；项目 CLAUDE.md 多一条常驻指向（迁移段 v7.2 → v7.3） |
| v7.2 | 2026-12-10 | v7.1 上线第一天的三处修补（同日部署到机器；项目在下次开会话时自动迁移）：检查挂在事件上、不挂在卡上（卡 Verify 绿了就收，事件没到的记 Now「欠检查」，同一事件一次评审；说不出具体事件就不跑）；绿 = 改动路径上的测试，全套只在真跑 / 部署 / 交付 / 会话收尾之前；上下文过 50 万 token 由机器级 hook `context-line` 在提交后提醒，判断后找安全停点交接、请人换会话；直办门槛改为「没改接口、数据格式、预登记口径」，卡的粒度写明（以前十几个 change 的一块），逐件路由；内核第 10 句补到线例外 |
| v7.1 | 2026-12-09 | 检查跟着事件走（v8 设计第一步，只改规则；同日部署到机器并迁移小分子、new_review_create 两个项目）：触发表六行取代「每个 change 至少一个 reviewer」；直办 / 探索；一张卡 = 一个看得见的结果；评审四条收敛（先说为哪件事、必修标准、最多两轮、返工只重跑改动路径）；断点写新交接后接着做，没敲定的不写成决定；backlog 去掉 8 KB 上限，hooks 3→2；机械信号 c；汇总加成本读数与减法、删末行追问；硬线要指得到出处；新增 `tools/`（读数脚本、共用评审运行器） |
| v7.0 | 2026-10-15 | change 形态脱离 OpenSpec（major）：一个 change 一个 `change.md`，主 spec 在 change 内就地改、差异 = git diff、归档 = git mv；critic 与 gate 读同一条 spec diff；退役 opsx 生成 skill / validate / archive 合并 / config 注入 / lite schema / route hook（hooks 3）/ OpenSpec CLI；并行前提 worktree-per-change |
| v6.1 | 2026-10-15 | superpowers 插件退役（立项 brainstorm 改为对话）；hooks 6→4（退役两个 superpowers 守卫，旧注册无害）；change-loop / value-review 加「随时可说主线错了，不必等回顾」 |
| v6.0 | 2026-10-15 | 船长模型（major）：问人只有四类、R2 不再人批、AI 决定记 `Decided:`；里程碑汇总取代 route check；fresh-context 方向反方；decisions 只收人裁定、watch 到期删行；change-loop 切除十余处过程约束；Hard Rules 9→7；路由两行、Now 三字段；bootstrap 带 v5.5→v6.0 迁移段（分批：new_review_create 先） |
| v5.5 | 2026-09-11 | 无人值守迁移可先提交后确认；North Star 删「当前阶段重点」，当前阶段只在 backlog Now（观察位 #7 升级） |
| v5.4 | 2026-09-11 | sports 首次迁移回灌：echo 配方改读 `$LASTEXITCODE` 并恢复代码页，hook 输出 UTF-8，Tier 1 提示语栈无关，迁移起点按形态推断 |
| v5.3 | 2026-09-11 | 版本戳：`VERSION` ↔ 项目 Toolkit 行 ↔ 机器标记文件，Session Start 比对触发迁移；迁移时机规则；接口兼容承诺 |
| v5.2 | 2026-09-11 | WORKFLOW.md 退役：hook 源码落 `hooks/`，archive 交回 OpenSpec CLI，opsx 约定下沉 config.yaml 模板；对齐 OpenSpec 1.13 |
| v5.1 | 2026-09-11 | 主线锚定：索引式 backlog、subagent 常设授权、spec critic、两层回顾 |
| v5.0 | 2026-08-14 | 减法重构：契约内核、两行路由、面向 2026 frontier class 模型（下限 Opus 5） |
| v4.1 | 2026-08-09 | v3 流程内核 + 四层工程模型；含首轮实测修正 |

版本间差异见 `GUIDE.md` §5 版本对照速查。

## License

MIT，见 `LICENSE`。
