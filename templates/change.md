# <change-id>
Route: 探索 | R<1-3> — <一行理由>
主线: 第 N 步 <change-id> | 第 N 步前置（只读测量 / enabling） | 支线（来源）| 等待期活
BASE: <路由时的 HEAD 短 hash——spec diff / WITHDRAWN / 归档后复原的基线；SPLIT 子 change 抄父的>

<!-- 探索卡只留：头部三行、Loop Contract 的 Outcome（想知道什么）/ Budget（最多花多少）/ Exit（到哪止损）/ Checks、Tasks、接手、注记、Close；其余段删掉。 -->

## Loop Contract
- Outcome: <做完后谁能观察到什么不同——操作者还是 North Star 用户，注明；不用代号>
- Verify: <具名命令 + 期望输出。"测试通过"四个字无效；写改动路径上的测试，全套不当例行项>
- Budget: <max 天数>
- Exit: DONE（Verify 全绿 + Outcome 落地；卡内到点的检查没跑成 → DONE-ungated）| BLOCKED（blockers 附后）| SPLIT（拆分方案）
- Decided: <可选；你替人定的事，一句一条，带决定账本的编号；难撤回（改数据契约 / 改配置身份 / 已外发 / 已花钱）标 ⚠>
- Checks: <只写事件就发生在本卡里的检查：change-loop 触发表第几行 — 为哪个事件；一行一条；事件在卡外的（以后的真跑、交付）不写这里，收卡时在 backlog Now 记「欠检查」；没有写「无」>

## Why
<≤10 行人话：问题、为什么现在、谁能观察到什么不同>

## Non-goals
- <…>

## Spec 改动
<一行一条；正文在主 spec，差异 = `git diff <BASE> -- <下面列出的文件>`；本 change 不动契约、或小项目无主 spec，写「无」>
- `<specs dir>/<cap>/spec.md`: ADDED <Requirement 名>
- `<specs dir>/<cap>/spec.md`: MODIFIED <名>（改了什么）
- `<specs dir>/<cap>/spec.md`: REMOVED <名>（理由）/ Decision <ID> 新增 / <ID> → Superseded

## Decisions
<可选；只写决定 Fails when / Superseded 的决策与备选，一条一段。★ = 路由时已写进主 spec Architectural Decisions（带 Fails when 与 Source），此处只留为什么与没选的备选；小项目不打 ★>
- ★ <决策>：为什么 / 失效前提 / 没选 <备选> 因为 <…>

## Scenarios
<本 change 不动主 spec 时写 WHEN/THEN；动了主 spec 只写端到端验收>
- WHEN <…> THEN <…>

## 流程
<可选：≥3 阶段且带分支 / 重试 / 多执行方才画，mermaid；顺序本身是契约时画在主 spec 那条 Requirement 里，这里不画>

## Tasks
<评审和全套测试不写成 task：评审跟着事件走，全套只在真跑、部署、交付、会话收尾之前跑>
- [ ] 1.1 <任务> — 验证：<命令 → 期望输出>

## 接手
<每到自然断点整段重写并提交；人随时可能换会话>
- 做到哪：<一两句 + 最后一个绿 commit>
- 下一步：<唯一一个动作>
- 没敲定的：<一条一句，带当前倾向和理由；不写成决定。没有写「无」>

## 注记
<失败注记 append：task id + tried / observed / hypothesis>

## Close
<append：每条 Verify 真输出 / Outcome 一行 / Checks 结果行（卡内跑了第几行、各评了哪个范围、几轮、必修与已知限度条数；抄各轮提交正文里的记录；事件在卡外的写「欠检查已记 Now」）/ Decided 聚合 / 出口态 / 读数；归档后订正追加于此>
