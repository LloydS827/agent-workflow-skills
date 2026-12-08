# Agent Workflow Skills · V0.5.0

一套**按需组合、零平台绑定、单技能自包含**的研发与知识工作流技能集，支持 **DeepSeek Harness（DSH）**、Codex、WorkBuddy、Antigravity 及其他兼容 Agent Skills 标准的工具。

全库按两层物理分桶（`skills/<bucket>/<skill-name>/SKILL.md`）组织为 **2 个纯开源分桶，共 17 项技能**（零跨目录相对链接，不绑定特定项目管理平台）：

| 分桶 | 前缀 | 定位 | 数量 | 安装建议 |
| --- | --- | --- | --- | --- |
| [skills/core/](skills/core/README.md) | `cav-*` | **Cav 通用核心技能**：跨领域适用（推敲、决策、五步精简、调研、论文、文档、PPT、导学、交接、通俗重讲、技能构建） | 12 项 | **推荐默认安装**（`--pack core`） |
| [skills/coding/](skills/coding/README.md) | `cavsw-*` | **CavSW 软件工程技能**：软件开发专用（TDD、双轴代码审查、六阶段故障诊断、逻辑/UI 原型、单任务与整方案任务实现） | 5 项 | 软件项目按需（`--pack coding`） |

> **V0.5.0 里程碑说明**：已完成全库体系化重构——全部 17 项技能均完成汉化优化、4 字中文名统一、防误触严格门控与对照验证；原 `upstream/`、`boundary/` 过渡桶及 Notion 强绑定套件已全部清理退役（项目主页布局等归位为工具原生模板，历史版本完整保留于 Git 标签 `v0.4.0`，MIT 归属见 [SOURCES.md](SOURCES.md)）。

## 安装

默认只安装**通用核心**（`core` 桶，12 项 `cav-*` 技能），软件研发项目可按需一并安装 `coding` 桶（`--pack core,coding`）；安装脚本会自动随附上游 MIT 许可副本。

### DeepSeek Harness（DSH，主力支持）

DSH 本地技能加载器（`@deepseek-ai/dsh-skill-filesystem`）直接扫描单层技能根目录（`<projectRoot>/.dsh/skills`、`<projectRoot>/.agents/skills`、`customSkillDirs` 或 `~/.dsh/skills`）。

**方式一：安装到业务项目（推荐）**

```sh
git clone --branch v0.5.0 https://github.com/LloydS827/agent-workflow-skills.git
cd agent-workflow-skills
python3 scripts/install.py "/path/to/project/.dsh/skills" --pack core
# 软件研发项目一并安装编码套件：
# python3 scripts/install.py "/path/to/project/.dsh/skills" --pack core,coding
python3 scripts/install.py "/path/to/project/.dsh/skills" --pack core --check
```

**方式二：在 DSH 配置中直接挂载分桶目录**

因 `skills/core/` 与 `skills/coding/` 本身已是单层 `<skill-name>/SKILL.md` 结构，可直接将其加入 DSH 的 `customSkillDirs`，无需复制即可自动发现与同步。

**方式三：维护者本机软链联调**

```sh
./scripts/link-skills.sh --pack core
# 或全部 17 项：./scripts/link-skills.sh --pack all
```

默认软链到 `~/.dsh/skills` 与 `~/.agents/skills`，`git pull` 即同步。

### 其他 Agent 工具

| 工具 | 业务项目内的技能目录或安装方式 |
| --- | --- |
| DeepSeek Harness（DSH） | `.dsh/skills/` 或 `.agents/skills/`（或 `customSkillDirs` 直接指向 `skills/core`／`skills/coding`） |
| Codex | `.agents/skills/`（`python3 scripts/install.py "/path/to/project/.agents/skills" --pack core`） |
| WorkBuddy | `.codebuddy/skills/`（`python3 scripts/install.py "/path/to/project/.codebuddy/skills" --pack core`） |
| 通用 Agent Skills 生态 | 支持 `npx skills@latest add LloydS827/agent-workflow-skills --skill=<技能名>` 单技能安装 |
| 其他文件型 Agent | 安装到 `team-skills/` 后按路径读取 `<技能名>/SKILL.md` |

查看可用技能包与完整列表：

```sh
python3 scripts/install.py --list
```

Windows 可用 `py -3`。遇到同名文件内容不同，安装脚本会在写入前列出冲突。[手动复制](docs/getting-started.md#手动复制安装) · [升级已有安装](docs/getting-started.md#团队如何更新)

## 按需组合工作流（非强制线性）

真实任务可任意单用或短链组合所需节点，无需机械走完全流程；详见 [工作流设计与按需组合指南](docs/workflow.md) 与 [合成练习示例](examples/meeting-actions.md)：

- **想法与方案定稿**：`cav-decision-map`（超大项目建决策地图） / `cav-grill-me`（单会话方案推敲） → `cav-simplify`（五步工作法精简定稿）
- **调研与知识吸收**：`cav-research`（一手调研）、`cav-paper-assistant` → `cav-paper-note`（论文精读与正式笔记）、`cav-teach`（跨会话专题导学）
- **正式交付（完全独立，按需组合）**：`cav-project-docs`（Word／PDF／Markdown 正式方案与预算）、`cav-ppt-creator`（可编辑 PPT 与 Excalidraw 架构图）
- **软件工程闭环（`--pack coding`）**：`cavsw-prototype` → `cavsw-implement`（协同 `cavsw-tdd`、`cavsw-code-review`）、`cavsw-debug`
- **随时穿插辅助**：`cav-wait-what`（通俗重讲）、`cav-handoff`（会话交接）、`/cav-skill-builder`（技能构建）

## 全部 17 项技能

受 DSH 与 `agentskills.io` 规范限制，原生命令名统一为全小写英文 kebab-case（DSH 输入 `/<技能名>`，Codex 输入 `$<技能名>`）。标注**“严格门控”**的 16 项技能支持**英文简名触发**（去 `cav-`／`cavsw-` 前缀及约定缩写如 `grillme`、`dmap`、`waitwhat`）或**中文名显式点名**（如“用「方案推敲」技能…”），普通中文对话未点名时不自动触发；`cav-skill-builder` 保持仅原生命令硬显式调用。

### 1. Core · Cav 通用核心技能（默认安装，12 项）

| 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 作用 |
| --- | --- | --- | --- | --- |
| [cav-grill-me](skills/core/cav-grill-me/SKILL.md) | 方案推敲 | `grill-me` / `grillme` / `grill` | 严格门控 | 沿设计树前沿逐轮追问理清方案，顺手识别术语与关键决策（默认不写盘，结束时可选保存 `GLOSSARY.md` 与 ADR）；也可直达维护术语表与 ADR |
| [cav-decision-map](skills/core/cav-decision-map/SKILL.md) | 决策地图 | `decision-map` / `dmap` / `wayfinder` | 严格门控 | 将超单会话的大范围探索规划为跨会话决策地图与决策子项，逐次收敛直至路线清晰（支持 `.decision-map/` 本地零配置兜底） |
| [cav-simplify](skills/core/cav-simplify/SKILL.md) | 方案精简 | `simplify` | 严格门控 | 按五步工作法（质疑需求→零基删除→仅优化留存→拦截过早加速→拦截过早自动化）压出最小可执行方案与验收条件 |
| [cav-wait-what](skills/core/cav-wait-what/SKILL.md) | 通俗重讲 | `wait-what` / `waitwhat` | 严格门控 | 暂停推进，补最小上下文并用平实短句与 `GLOSSARY.md` 规范词重讲上一条没听懂的回复（零写盘） |
| [cav-handoff](skills/core/cav-handoff/SKILL.md) | 会话交接 | `handoff` | 严格门控 | 压缩当前对话为带时间戳、时效警示、去重引用与建议技能的脱敏交接文档，默认存至系统临时目录 |
| [cav-research](skills/core/cav-research/SKILL.md) | 一手调研 | `research` | 严格门控 | 优先派发独立上下文后台子 Agent 查证官方文档／源码等一手来源，输出带逐条引用的 Markdown 笔记 |
| [cav-teach](skills/core/cav-teach/SKILL.md) | 专题导学 | `teach` | 严格门控 | 在独立学习工作区跨会话系统带学，维护学习使命、一手资料库、ZPD 学习记录与可交互单课讲义 |
| [cav-paper-assistant](skills/core/cav-paper-assistant/SKILL.md) | 论文精读 | `paper-assistant` | 严格门控 | 陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作笔记 |
| [cav-paper-note](skills/core/cav-paper-note/SKILL.md) | 论文笔记 | `paper-note` | 严格门控 | 将论文共读记录、讨论和指定范围阅读整理或续写为正式笔记，按存放处 README 归档维护索引 |
| [cav-ppt-creator](skills/core/cav-ppt-creator/SKILL.md) | PPT 制作 | `ppt-creator` | 严格门控 | 规划、制作与修订可编辑演示稿：简洁页标题、Excalidraw 架构图、配图排版与交付检查 |
| [cav-project-docs](skills/core/cav-project-docs/SKILL.md) | 正式文档 | `project-docs` | 严格门控 | 将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算 |
| [cav-skill-builder](skills/core/cav-skill-builder/SKILL.md) | 技能构建 | *（仅原生命令）* | 仅硬显式 | 从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效 |

### 2. Coding · CavSW 软件工程技能（按需安装，5 项）

| 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 作用 |
| --- | --- | --- | --- | --- |
| [cavsw-tdd](skills/coding/cavsw-tdd/SKILL.md) | 测试驱动 | `tdd` | 严格门控 | 先确认公共接口接缝，按红→绿垂直切片写行为测试与最小实现，拒绝实现耦合与同义反复 |
| [cavsw-code-review](skills/coding/cavsw-code-review/SKILL.md) | 代码审查 | `code-review` / `review` | 严格门控 | 从固定基点并行执行规范（含 Fowler 12 项异味基线）与需求双轴审查，独立汇报不混排 |
| [cavsw-debug](skills/coding/cavsw-debug/SKILL.md) | 故障诊断 | `debug` / `diagnose` / `diagnosing-bugs` | 严格门控 | 六阶段疑难 Bug 与性能退化排查：紧致可报红回路→最小化→可证伪假设→插桩→修复清理 |
| [cavsw-prototype](skills/coding/cavsw-prototype/SKILL.md) | 原型验证 | `prototype` / `proto` | 严格门控 | 构建可抛弃最小原型：逻辑用单文件可双击 HTML，UI 用同路由 3 套结构差异变体 |
| [cavsw-implement](skills/coding/cavsw-implement/SKILL.md) | 任务实现 | `implement` / `implement-all` | 严格门控 | 2 合 1：按规格实现单任务（模式 A）或并行编排集成整份软件方案（模式 B），平台无关 |

[技能目录与产出](docs/skills.md) · [上手说明](docs/getting-started.md) · [工作流指南](docs/workflow.md) · [定制与贡献](CONTRIBUTING.md) · [来源与许可](SOURCES.md) · [验证记录](docs/validation.md)
