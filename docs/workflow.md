# 工作流设计与按需组合指南

本技能库不是一条要求从头走到尾的僵化瀑布流水线，而是一组**高内聚、低耦合、零平台绑定的能力节点**。真实工作中，多数任务只需按需组合 **1–3 个节点**；每个技能均保持单技能自包含，可独立安装与单独使用。

## 一、核心设计哲学：方法归 Skill，结构归 Template

- **Skill 只承载可复用的判断与推进方法**（如何追问、如何按五步工作法做减法、如何双轴审查、如何红→绿测试），不写死特定文档工具或项目管理系统。
- **页面布局、数据库字段与项目首页结构交给工具原生 Template**（如 Notion 模板、Craft 文档模板、GitHub Issue 模板或仓库 `README.md`），不塞进 Skill 造成耦合与脆性。
- **人的决定与原始证据始终保留**：Agent 在授权范围内查事实、起草、诊断与执行；价值取舍、目标变更与验收口径由人拍板。

---

## 二、五大能力模块与常见短组合

### 1. 想法与决策收敛（开工前把方向和范围做对）

| 场景 | 选用技能 | 典型产物与出口 |
| --- | --- | --- |
| 模糊想法、单会话需求澄清、统一术语或记录 ADR | [cav-grill-me](../skills/core/cav-grill-me/SKILL.md)（方案推敲） | 逐轮前沿追问与共识摘要；默认零写盘，收敛后可选保存 `GLOSSARY.md` 与 `docs/adr/` |
| 超单会话的大项目探索、存在战争迷雾与阻塞依赖 | [cav-decision-map](../skills/core/cav-decision-map/SKILL.md)（决策地图） | 跨会话低分辨率决策地图与独立决策子项（支持外部 tracker 或 `.decision-map/` 零配置兜底） |
| 候选方案过重、怀疑存在伪需求或过早加速／自动化 | [cav-simplify](../skills/core/cav-simplify/SKILL.md)（方案精简） | 五步工作法诊断（质疑需求→零基删除→仅优化留存→拦截过早加速／自动化）或最小可执行定稿 |

- **常见组合**：
  - *一般新项目*：`cav-grill-me` → `cav-simplify`（跳过不必要的大地图）
  - *半年期大型探索*：`cav-decision-map`（建图）→ 逐次会话调用 `cav-grill-me` / `cav-research` / `cavsw-prototype` 收敛子项 → `cav-simplify` 定稿

### 2. 知识吸收与深度调研

| 场景 | 选用技能 | 典型产物与出口 |
| --- | --- | --- |
| 查官方文档、源码、标准规范或核实二手传闻 | [cav-research](../skills/core/cav-research/SKILL.md)（一手调研） | 独立上下文核查一手来源，输出带逐条引用的单份 Markdown 笔记，显式标出缺口 |
| 精读单篇论文、逐节解构与手算难点讨论 | [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md)（论文精读） | 防剧透冷读路线、可见原文解构、难点手算与可续写工作笔记 |
| 把共读记录或速通理解归档为正式论文笔记 | [cav-paper-note](../skills/core/cav-paper-note/SKILL.md)（论文笔记） | 按目标笔记库 README 规范保存、维护索引与往返链接（不补写未读章节） |
| 跨多会话系统掌握一门新技能或学科概念 | [cav-teach](../skills/core/cav-teach/SKILL.md)（专题导学） | 独立学习工作区：`MISSION.md`、`RESOURCES.md`、ZPD 学习记录、可交互单课与速查卡 |

- **常见组合**：
  - *精读并归档论文*：`cav-paper-assistant` → `cav-paper-note`（已有读书记录时可直接单用 `cav-paper-note`）
  - *系统学新技术*：`cav-teach`（资料缺口按需配合 `cav-research`）

### 3. 正式材料与汇报交付（彻底解耦，单用／组合皆可）

| 场景 | 选用技能 | 典型产物与出口 |
| --- | --- | --- |
| 对外 Word／PDF／Markdown 方案、报告或预算工作簿 | [cav-project-docs](../skills/core/cav-project-docs/SKILL.md)（正式文档） | 术语一致、全文自包含、图文并茂且外部读者可独立决策的正式文档 |
| 技术评审、方案汇报或教学演示稿 | [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md)（PPT 制作） | 单行简洁页标题、Excalidraw 架构图与源文件留存、排版协调的可编辑 PPTX |

- **解耦与协同约定**：`cav-project-docs` 与 `cav-ppt-creator` 互零依赖，均可单独安装和使用。当一次交付需要**同时产出 Word 方案与汇报 PPT** 时，在工作流层按需组合调用两者，传入**同一份事实源、规范术语表与复用图表**即可保持双端同源一致。

### 4. 软件工程闭环（`--pack coding` 可选套件）

| 场景 | 选用技能 | 典型产物与出口 |
| --- | --- | --- |
| 快速验证状态机逻辑或探索 3 套 UI 布局方案 | [cavsw-prototype](../skills/coding/cavsw-prototype/SKILL.md)（原型验证） | 单文件可双击逻辑 HTML 演示或同路由多变体 UI 原型，验证后结论进主干、原型进临时分支 |
| 按已确认规格实现单任务或并行编排整份软件方案 | [cavsw-implement](../skills/coding/cavsw-implement/SKILL.md)（任务实现） | 模式 A（单任务）或模式 B（整方案并行编排与集成验收），交付提交哈希与实测证据 |
| 测试驱动开发新功能或修 Bug | [cavsw-tdd](../skills/coding/cavsw-tdd/SKILL.md)（测试驱动） | 先确认公共接口接缝，按红→绿垂直切片写行为测试与最小实现 |
| 从固定基点审查分支、PR 或未提交改动 | [cavsw-code-review](../skills/coding/cavsw-code-review/SKILL.md)（代码审查） | 并行独立汇报 `## Standards`（规范＋异味）与 `## Spec`（需求），绝不跨轴混排 |
| 排查疑难 Bug 或性能退化 | [cavsw-debug](../skills/coding/cavsw-debug/SKILL.md)（故障诊断） | 紧致可报红回路→复现最小化→3–5 条可证伪假设→定向插桩→正确接缝回归修复→清理 |

- **常见组合**：
  - *常规功能开发*：`cav-grill-me` → `cav-simplify` → `cavsw-implement`（内部协同 `cavsw-tdd` 与 `cavsw-code-review`）
  - *复杂交互／状态模型先探路*：`cavsw-prototype` → `cavsw-implement`
  - *线上／测试故障止血*：`cavsw-debug` → `cavsw-code-review`

### 5. 对话辅助与技能演进（任意时刻穿插）

- **上一条太晦涩没听懂** → [cav-wait-what](../skills/core/cav-wait-what/SKILL.md)（通俗重讲，零写盘、对齐 `GLOSSARY.md`）
- **长对话切换全新会话** → [cav-handoff](../skills/core/cav-handoff/SKILL.md)（会话交接，脱敏写入 `$TMPDIR`，带时效警示与建议技能）
- **沉淀新技能或修订已有技能** → [cav-skill-builder](../skills/core/cav-skill-builder/SKILL.md)（技能构建，仅原生命令硬显式 `/cav-skill-builder`）

---

## 三、接入个人／团队多工具栈的参考范式

本仓库刻意不内置任何单一协作平台的强绑定技能。在真实研发与个人知识管理中，推荐把**工具职责**与**技能职责**解耦：

| 工具层级（举例，可任意替换） | 负责什么 | 配套调用哪些技能 |
| --- | --- | --- |
| **本地规划目录／Git 仓库** | 总体规划、代码、数据、实验日志、`GLOSSARY.md`、`docs/adr/`、`.decision-map/` | `cav-decision-map`、`cav-grill-me`、`cav-simplify`、`cav-research`、`cavsw-*` |
| **个人知识与方案笔记**（如 Craft / Obsidian / 本地 Markdown） | 个人架构思考、长期主题笔记、正式论文归档（按库内 README 约定维护索引） | `cav-paper-assistant` → `cav-paper-note`、`cav-teach` |
| **团队协作与项目主页**（如 Notion / GitHub / GitLab / 飞书） | 用平台**原生模板（Template）**承载项目主页、议题看板与共享状态 | 将 `cav-simplify` 定稿或 `cavsw-implement` 验收证据按团队既有格式同步 |
| **日程与待办管理**（如滴答清单 / 日历） | 个人四象限排程、提醒与截止日期 | 人工或轻量任务工具维护，不混入工程技能正文 |
| **文献检索与引文库**（如 Zotero / Undermind） | 文献海选、PDF 收藏、BibTeX 引文管理 | 筛出目标论文后交给 `cav-paper-assistant` 精读与 `cav-paper-note` 成稿 |
| **对外交付载体**（Word / PDF / PPTX / Excalidraw） | 客户方案、评审汇报、预算工作簿 | `cav-project-docs`、`cav-ppt-creator` |

> **一条防膨胀经验**：当你想把某套固定目录结构、看板列或页面排版写进 Skill 时，先用 `cav-simplify` 的思路反问——**这是“判断方法”，还是“模板配置”？** 若只是模板配置，直接放进工具原生模板或项目 `README.md`，保持技能库轻盈通用。
