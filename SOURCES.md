# 来源与版本

## 本次导入

2026-11-02 以 P00CodingAgent 个人工作流在 2026-10-30 确认的 **24 项在用技能**为起点。首次迁入的五项自建技能和两份共享参考共 13 个文件。本次补入 19 项 Matt 技能共 60 个文件。两批共 73 个技能文件，均保留导入时的内容与目录内布局。[SHA-256 清单与上游目录对照](docs/source-baseline.json)

| 来源 | 包含的技能 |
| --- | --- |
| 维护者工作流 | init-notion-project、to-notion、simplify、to-pm、project-docs，另含原 `_shared/` 的项目布局与写入约定（现已封装为 `notion-workspace-rules`） |
| Matt Pocock · engineering | code-review、codebase-design、diagnosing-bugs、domain-modeling、grill-with-docs、implement、implement-spec、improve-codebase-architecture、prototype、research、retro、setup-matt-pocock-skills、tdd、triage、wayfinder |
| Matt Pocock · productivity | grilling、handoff、teach、writing-for-agents |

19 项技能按个人工作流采用的版本迁入。导入时将每项的全部相对路径和 Git blob 哈希与上游提交 `5beb35b040e3de97e54fa9e386d7e42d15c295c2` 的文件树核对，60 个文件全部一致。Matt Pocock 的版权声明和 MIT 许可全文随这些文件保留。[固定版本源码](https://github.com/mattpocock/skills/tree/5beb35b040e3de97e54fa9e386d7e42d15c295c2) · [上游许可副本](licenses/mattpocock-skills-MIT.txt)

## 工作流和设计依据

[工作流设计](docs/workflow.md)、[术语表](GLOSSARY.md)和[自建技能设计与验收](docs/custom-skill-design.md)来自个人工作流定稿的 README、术语表及项目设计记录。迁入的内容涵盖工作方法、工具分工、交接与验收，案例采用合成输入。初版 README 的组织参考了 Matt 项目的使用入口与贡献说明。

2026-10-30 建立项目目录时参考的上游 README 和 CONTRIBUTING.md 的 Git blob 分别为 `f7038f139299985eea6c3e18398dbafb379a0010` 和 `5895f1e8ac654a9c477243b187cbe901cd614d72`。技能源码采用上表所列的固定版本。

to-notion 借鉴 to-spec 综合已有讨论的做法，to-pm 沿用 to-tickets 按成果拆分任务的思路。simplify 检查删除一项工作后复杂度去了哪里，project-docs 合并了维护者原有 formal-project-docs 的工作方法和审校清单，涵盖正式行文、预算口径、跨文件一致性、外部读者独立阅读与最终呈现检查。项目内统一从 project-docs 调用。to-spec 和 to-tickets 在这里是设计出处；当前主流程通过 to-notion 和 to-pm 运行。原型、测试、审查与研究等实际调用的支撑技能已随项目收录。

旧入口 to-linear 在个人工作流中已退役，历史设计由 to-pm 的设计说明承接。文档、演示文稿、表格和 PDF 制作能力，以及 Notion 连接器等，由目标运行环境提供。

## 后续修订

- **2026-12-08 · V0.5.0（移除 Notion 强绑定套件、收口为纯开源两桶并重构工作流）**：按“方法归 Skill、结构归 Template”原则移除 `skills/notion/` 全部 4 项 Notion 强绑定技能（`init-notion-project`、`to-notion`、`to-pm`、`notion-workspace-rules`，历史源码永久保留于 Git 标签 `v0.4.0`），全库收口为 **17 项纯粹、零平台绑定的开源技能**（`core=12`、`coding=5`）。同步更新 `scripts/check.py`、`scripts/install.py`（`--pack core|coding|all`）、`scripts/link-skills.sh`，并重构 `docs/workflow.md` 为按需组合的非线性节点指南与多工具接入范式。
- **2026-12-07 · 第 5 步（构建 `skills/coding/` 5 项 `cavsw-*` 软件工程套件并清空过渡桶）**：参照上游 [mattpocock/skills `v1.3.2`（`3e16bfae7f8810fc16e49adce5e7fe0773c79762`）](https://github.com/mattpocock/skills/tree/3e16bfae7f8810fc16e49adce5e7fe0773c79762)（MIT 许可，作者 Matt Pocock），对剩余 12 项技能（`upstream/` 10 项 + `boundary/` `implement`、`implement-all`）完成筛选与物理隔离，新建独立可选分桶 `skills/coding/`（`--pack coding`，统一 `cavsw-*` 前缀与严格门控），清空移除 `skills/upstream/` 与 `skills/boundary/` 两个过渡桶，全库收口为 **21 项技能**（`core=12`、`coding=5`、`notion=4`）：
  - [cavsw-tdd](skills/coding/cavsw-tdd/SKILL.md)（「测试驱动」，源自 `engineering/tdd`）：`tests.md` 与 `mocking.md` 归入 `references/`；移除对已淘汰 `codebase-design` 的悬空引用（改为内联“窄接口、深模块”提示），更新 `code-review` 引用至 `cavsw-code-review`。
  - [cavsw-code-review](skills/coding/cavsw-code-review/SKILL.md)（「代码审查」，源自 `engineering/code-review`）：Fowler 12 项异味基线拆至 `references/smell-baseline.md`；移除 `/setup-matt-pocock-skills` 前置提示，改为零配置多源定位规格（含 `.decision-map/`）；补充无子 Agent 环境下的两次独立顺序审查降级。
  - [cavsw-debug](skills/coding/cavsw-debug/SKILL.md)（「故障诊断」，源自 `engineering/diagnosing-bugs`）：保留完整六阶段诊断闭环，10 种反馈回路拆至 `references/feedback-loops.md`，保留并汉化 `scripts/hitl-loop.template.sh`（统一 `[REDACTED]` 脱敏占位）。
  - [cavsw-prototype](skills/coding/cavsw-prototype/SKILL.md)（「原型验证」，源自 `engineering/prototype`）：`LOGIC.md` 与 `UI.md` 汉化归入 `references/logic-prototype.md` 与 `references/ui-prototype.md`；同步更新 `cav-decision-map` 中的引用。
  - [cavsw-implement](skills/coding/cavsw-implement/SKILL.md)（「任务实现」，2 合 1，整合原 `boundary/implement` 与 `boundary/implement-all`，源出 Matt `implement`／`implement-spec`）：合并为单任务（模式 A）与整方案并行编排集成（模式 B）双分支，彻底剥离 Notion／`to-pm`／`notion-workspace-rules` 硬耦合，细节收至 `references/orchestration-guide.md`。
  - **经筛选移除（6 项）**：`codebase-design`、`improve-codebase-architecture`、`retro`、`triage`、`writing-for-agents`、`setup-matt-pocock-skills`（历史导入 SHA-256 仍保留于 `docs/source-baseline.json`）。
- **2026-12-07 · 第 4 步（`cav-simplify`「方案精简」五步工作法重构与解耦）**：将原维护者自建 `skills/boundary/simplify` 彻底剥离 Notion／`to-notion`／`to-pm`／`notion-workspace-rules` 硬耦合，参考五步工作法（质疑需求 → 零基删除 → 仅优化留存 → 拦截过早加速 → 拦截过早自动化）升级重构为跨领域通用的 [cav-simplify](skills/core/cav-simplify/SKILL.md) 并新增按需参考 `references/five-step-guide.md`（含四类反模式与四个跨领域极简样例），沿用 `【方案精简】` 严格门控约定迁入 `skills/core/`（全库 28 项：`core=12`、`upstream=10`、`boundary=2`、`notion=4`）。下游 `skills/notion/` 与 `skills/boundary/implement-all` 改为单向引用 `cav-simplify`（零反向耦合）。`boundary/` 剩余 2 项软件实现技能（`implement`、`implement-all`）保留待后续与编码类技能统一改造。
- **2026-12-07 · 第 3 步第 2 批（高频通用小技能改造并合入 `core/`）**：参照上游 [mattpocock/skills `v1.3.2`（`3e16bfae7f8810fc16e49adce5e7fe0773c79762`）](https://github.com/mattpocock/skills/tree/3e16bfae7f8810fc16e49adce5e7fe0773c79762)（MIT 许可，作者 Matt Pocock），将原 `handoff`、`research`、`teach` 连同上游新增 `wait-what` 改造为 4 项 `cav-*` 技能并统一合入 `skills/core/`（全库 28 项：`core=11`、`upstream=10`、`boundary=3`、`notion=4`），移除 `skills/upstream/` 中对应的 3 份旧英文副本；全部沿用“4 字中文名 + `【中文名】` 前缀 + 英文简名／中文显式点名严格门控”规范。除中文化外主要行为变化：
  - [cav-wait-what](skills/core/cav-wait-what/SKILL.md)（「通俗重讲」，源自 `v1.3.2` 新增 `productivity/wait-what`）：将航空简化技术英语（ASD-STE100）本地化为受控平实中文规则（先结论后展开、短句主动语态、一词一义、随文白话解释术语；英文对话仍沿用 ASD-STE100），保留最小上下文补齐与 `GLOSSARY.md`／`GLOSSARY-MAP.md` 术语对齐，明示零写盘且待用户确认后再继续。
  - [cav-handoff](skills/core/cav-handoff/SKILL.md)（「会话交接」，源自 `productivity/handoff`）：吸收 `v1.3.2` 顶部时间戳与时效警示（提醒接手 Agent 先核对分支／PR／Issue 实时状态）；保留系统临时目录落盘（不污染工作区）、去重引用、脱敏打码与 `Suggested skills`（优先推荐 `cav-*` 名），补全 6 段精简结构与命名建议。
  - [cav-research](skills/core/cav-research/SKILL.md)（「一手调研」，源自 `engineering/research`）：吸收 `v1.3.2`“新上下文窗口后台子 Agent”要求并补充无子 Agent 环境降级说明；强化版本号／提交哈希／查阅日期与“二手线索／来源冲突／访问受限”显式标注；同步更新 `cav-decision-map` 与 `cav-project-docs` 的调用名引用。
  - [cav-teach](skills/core/cav-teach/SKILL.md)（「专题导学」，源自 `productivity/teach`）：对齐 `v1.3.2`（移除旧 `GLOSSARY-FORMAT.md`），将 3 份根目录格式模板与课时设计细则收敛为 `references/workspace-formats.md` 与 `references/lesson-design.md`；新增**非空目录初始化前先确认学习子目录**护栏（防污染代码仓根目录），补充用户明确偏好纯 Markdown 时的轻量替代选项，完整保留知识／技能／智慧、流畅度 vs 存储强度、ZPD、旧学习记录保留标 `superseded` 及防泄题等长选项测验规范。
- **2026-12-07 · `core/` 中文名统一与严格门控触发约定**：统一全桶 4 字风格中文名、`short_description` 的 `【中文名】` 前缀与严格门控 `description`（仅英文名／简名或中文显式点名触发，禁普通中文误触；`cav-skill-builder` 保持硬显式 `disable-model-invocation: true`）。
- **2026-12-07 · 第 3 步第 1 批（Grill 家族合并与 `wayfinder` 更名优化并合入 `core/`）**：参照上游 [mattpocock/skills `v1.3.2`（`3e16bfae7f8810fc16e49adce5e7fe0773c79762`）](https://github.com/mattpocock/skills/tree/3e16bfae7f8810fc16e49adce5e7fe0773c79762)（MIT 许可，作者 Matt Pocock），完成原 `grilling`、`grill-with-docs`、`domain-modeling`、`wayfinder` 及上游新增 `grill-me` 的中文化、合并精简与盲测对照，统一迁入 `skills/core/`（全库调整为 27 项：`core=7`、`upstream=13`、`boundary=3`、`notion=4`），并移除 `skills/upstream/` 中对应的 4 份旧英文副本。项目逻辑上所有 `cav-*` 技能在 `core/` 内统一归类、不再内部拆分来源；法律归属与许可在本文件与 `licenses/mattpocock-skills-MIT.txt` 完整保留。除翻译与中文术语本地化外，主要行为变化如下：
  - [cav-grill-me](skills/core/cav-grill-me/SKILL.md)（4 合 1，整合 `productivity/grilling`、`productivity/grill-me`、`engineering/grill-with-docs` 与 `engineering/domain-modeling`）：消除薄壳包装与多入口负担；`SKILL.md` 负责设计树前沿追问（吸收 `v1.3.2` 新上下文子 Agent 查事实、无子 Agent 降级、分批控制题量、共识摘要），`references/domain-modeling.md` 按需加载术语表与 ADR 规范（吸收 `v1.3.2` 术语加粗互引与替代后删除旧 ADR 规则，并泛化至非纯代码项目）；追问期间**默认零写盘**，顺手提示术语冲突与 ADR 候选，收敛后由用户决定是否落盘（同时保留直达术语／ADR 分支与显式要求边聊边记的选项）；改为隐式／显式均可，支持中文自然语言触发与跨技能直接调用。
  - [cav-decision-map](skills/core/cav-decision-map/SKILL.md)（源自 `engineering/wayfinder` 并更名）：以更直观的 `cav-decision-map` 命名（与单次发散头脑风暴区分）；将地图模板、子项模板与跟踪器约定拆至 `references/map-and-tracker.md`；移除 `/setup-matt-pocock-skills` 前置阻塞，未配置外部 tracker 时零配置默认落盘至 `.decision-map/<slug>/map.md` + `tickets/DM-NN-<slug>.md`（标签 `decision-map:*`，既有项目若沿用 `.wayfinder/` 或 `wayfinder:*` 则无缝保持兼容）；明确保留未关闭子项不写进地图正文、子项正文不重复写类型、单会话最多解 1 票等核心约束；改为隐式／显式均可支持中文自然语言触发，并新增“写盘／建票前必须先确认跨会话需求与终点”护栏及未装 `cav-grill-me` 时的单技能兜底说明。
- **2026-12-04 · 仓库分层与单技能自包含重构（第 1 步）**：借鉴 `mattpocock/skills` 的两层物理分桶与单技能自包含约定，将 `skills/` 重组为 `core/`（5 项自建通用技能，开源核心）、`upstream/`（17 项 Matt 原版）、`boundary/`（3 项待解耦过渡技能）和 `notion/`（4 项 Notion 强绑定自用套件）。原顶层 `skills/_shared/` 封装为 `skills/notion/notion-workspace-rules/`（含 `references/notion-project.md` 与 `references/record-writing.md`），消除全部技能的跨目录 `../` 硬链接。安装脚本改为默认仅安装 `--pack core`，主力支持 DeepSeek Harness（DSH）等合规工具，并新增本机软链脚本 `scripts/link-skills.sh`。
- **2026-12-04 · 第 2 步重构收官（`cav-ppt-creator`）**：完成原 `ppt-creater` 的内部重构与独立盲测对照，修正拼写并更名为 [cav-ppt-creator](skills/core/cav-ppt-creator/SKILL.md)。强化单行简洁页标题与连读主线、Excalidraw 架构图优先策略（保留源文件）、真实图／生成图分工，并与 `cav-project-docs` 彻底解耦（各自独立可用，需要双端同步时在工作流层组合）。至此 `core/` 全部 5 项开源通用核心技能重构完成。
- **2026-12-04 · 第 2 步重构（`cav-project-docs`）**：移除原语雀私有表述，专注正式文字方案、报告与预算工作簿（不再硬绑定演示稿技能），强化唯一规范术语表（跨摘要／正文／表格／图内文字／图注一致）、全文自包含、图文并茂与 Word 排版规范，经独立盲测对照后更名为 [cav-project-docs](skills/core/cav-project-docs/SKILL.md)。
- **2026-12-04 · 第 2 步重构（`cav-paper-note`）**：参考实际论文笔记库实践，完成原 `paper-note` 的内部重构与三场景独立盲测对照，更名为 [cav-paper-note](skills/core/cav-paper-note/SKILL.md)，新增按需参考 `references/note-structure-and-checks.md`。补充目标导向速通的“阅读定位（本次记录口径）”、五类证据来源区分（含纸面与公开代码差异、读者自测）、续写保留既有图片／附件块、阅读状态护栏与多目标写入超时恢复。
- **V0.24**：收录维护者新建的原 `paper-note`（现 [cav-paper-note](skills/core/cav-paper-note/SKILL.md)），团队自建技能增至 9 项，全库共 28 项。本次导入技能正文与调用配置共 2 个文件，按项目约定将 Codex 显示名统一为 `paper-note`。技能支持按任务自动选用，也可点名调用。它承接论文共读后的成稿、阶段性归档和已有笔记更新，保存位置、命名、索引及工具遵循本次请求和笔记存放处的 README。
- **V0.23**：收录维护者新建的原 `ppt-creater`（现 [cav-ppt-creator](skills/core/cav-ppt-creator/SKILL.md)），团队自建技能增至 8 项，全库共 27 项。本次导入入口、三份参考、调用配置和 PPTX 盘点脚本共 6 个文件，按项目约定将 Codex 显示名统一为 `ppt-creater`。技能支持按任务自动选用，也可点名调用；正式材料入口 `project-docs` 接入其演示稿流程。实际制作、渲染与图像生成能力由运行环境提供。
- **2026-12-04 · 第 2 步重构起步（`cav-` 前缀约定与 `cav-skill-builder`）**：确立自有及重构升格技能统一采用全小写 `cav-` 前缀（遵循 DSH 与 `agentskills.io` 的 kebab-case 命名规范）。率先完成原 `skill-builder` 的内部重构与独立盲测对照，更名为 [cav-skill-builder](skills/core/cav-skill-builder/SKILL.md)，新增 `references/packaging-and-eval.md`。
- **2026-12-04 · 第 2 步重构（`cav-paper-assistant`）**：完成原 `paper-assistant` 的内部重构与三场景独立盲测对照，更名为 [cav-paper-assistant](skills/core/cav-paper-assistant/SKILL.md)。强化冷读防剧透、未见原文防先验记忆脑补、场景迁移事实/假设边界及与正式成稿技能的分工交接。
- **V0.22**：新增两项团队自建技能。原 `skill-builder`（现 [cav-skill-builder](skills/core/cav-skill-builder/SKILL.md)）来自团队修订及试用技能的实践；原 `paper-assistant`（现 [cav-paper-assistant](skills/core/cav-paper-assistant/SKILL.md)）来自团队根据 Andrej Karpathy 阅读法整理的论文陪读流程。本版统一以英文调用名作为 Codex 显示名，并支持沿用已有 Notion 项目的版式与看板设置。
- **V0.21**：将上游 `implement-spec` 更名为 `implement-all`，负责跨 Issue 调度与集成验收；`implement` 承接单张 Issue 或其中一步（现已解耦 2 合 1 为 [cavsw-implement](skills/coding/cavsw-implement/SKILL.md)）。上表和导入快照保留上游原名。

每项导入技能都在本项目内继续维护。中文化时保留作者与许可，记录翻译之外的行为变化；可用文件清单或上游固定版本回看修订前内容。项目自有内容的发行许可和公开发布方式另行确定。

首次跨工具适配在五项自建技能的 `SKILL.md` 中补齐了 `disable-model-invocation: true`，使读取该字段的客户端也能沿用项目的显式调用约定。原始 SHA-256 清单保留作对照。安装包含 Matt 衍生技能的包（`core`／`coding`）时，安装脚本会将上游许可副本一并复制到目标目录。
