# Agent Workflow Skills · V0.3.0

一套可按需组合的研发与知识工作流技能集，支持 **DeepSeek Harness（DSH）**、Codex、WorkBuddy、Antigravity 及其他兼容 Agent Skills 标准的工具。

当前仓库按社区主流的**两层物理分桶（`skills/<bucket>/<skill-name>/SKILL.md`）**重构分层，全库共 **28 项技能**（含 1 项 Notion 自用约定技能），且每项技能均保持**单技能自包含**（无跨目录相对链接）：

| 分桶 | 定位 | 数量 | 安装建议 |
| --- | --- | --- | --- |
| [skills/core/](skills/core/README.md) | **Cav 通用核心技能（开源核心）**：统一采用 `cav-*` 前缀，不依赖特定项目管理工具，可跨环境直接使用 | 11 项 | **推荐默认安装**（`--pack core`） |
| [skills/upstream/](skills/upstream/README.md) | **尚未改造的 Matt Pocock 原版技能**：保留上游英文原版（MIT 许可），以软件编码类为主 | 10 项 | 按需安装（`--pack upstream`） |
| [skills/boundary/](skills/boundary/README.md) | **边界待解耦技能（过渡桶）**：方法论通用但尚含 Notion／`to-pm` 耦合，后续解耦后迁入开源桶 | 3 项 | 过渡期按需（`--pack boundary`） |
| [skills/notion/](skills/notion/README.md) | **Notion 强绑定自用套件**：维护者／团队自用的 Notion 主页与双库工作流 | 4 项 | **仅团队自用，不推荐社区默认安装**（`--pack notion`） |

> **当前阶段说明**：基于 `v0.3.0` 基线已完成第 1 步（四桶物理分层、单技能自包含与 DSH 按包安装）、第 2 步（首批 5 项 `cav-*` 核心技能盲测重构），并已推进第 3 步前两批（对齐 `mattpocock/skills` `v1.3.2` 完成 `cav-grill-me`「方案推敲」、`cav-decision-map`「决策地图」、`cav-wait-what`「通俗重讲」、`cav-handoff`「会话交接」、`cav-research`「一手调研」、`cav-teach`「专题导学」改造，统一中文名与严格门控规则并合入 `skills/core/`，MIT 归属见 [SOURCES.md](SOURCES.md)）。后续将继续处理剩余软件编码类技能、`boundary/` 解耦及开源／自用工作流梳理。

## 安装

默认只安装**开源核心**（`core` 桶，11 项 `cav-*` 通用核心技能，安装脚本会自动随附上游 MIT 许可副本），不带入维护者个人／团队强绑定的 `notion` 套件。

### DeepSeek Harness（DSH，主力支持）

DSH 的本地技能加载器（`@deepseek-ai/dsh-skill-filesystem`）直接扫描单层技能根目录（`<projectRoot>/.dsh/skills`、`<projectRoot>/.agents/skills`、`customSkillDirs` 或 `~/.dsh/skills`）。

**方式一：安装到业务项目（推荐）**

```sh
git clone --branch v0.3.0 https://github.com/LloydS827/agent-workflow-skills.git
cd agent-workflow-skills
python3 scripts/install.py "/path/to/project/.dsh/skills" --pack core
python3 scripts/install.py "/path/to/project/.dsh/skills" --pack core --check
```

**方式二：在 DSH 配置中直接挂载 `skills/core`**

因 `skills/core/` 本身已是单层 `<skill-name>/SKILL.md` 结构，可直接将克隆后的 `agent-workflow-skills/skills/core` 加入 DSH 的 `customSkillDirs`（无需复制即可自动发现与热更新）。后续开源核心稳定后，将提供原生 DSH Plugin 组合包（`dsh.bundle`）。

**方式三：维护者本机软链联调**

```sh
./scripts/link-skills.sh --pack core
```

默认软链到 `~/.dsh/skills` 与 `~/.agents/skills`，`git pull` 即同步。

### 其他 Agent 工具

| 工具 | 业务项目内的技能目录或安装方式 |
| --- | --- |
| DeepSeek Harness（DSH） | `.dsh/skills/` 或 `.agents/skills/`（或配置 `customSkillDirs` 指向 `skills/core`） |
| Codex | `.agents/skills/`（使用 `python3 scripts/install.py "/path/to/project/.agents/skills" --pack core`） |
| WorkBuddy | `.codebuddy/skills/`（使用 `python3 scripts/install.py "/path/to/project/.codebuddy/skills" --pack core`） |
| 通用 Agent Skills 生态 | 支持 `npx skills@latest add LloydS827/agent-workflow-skills --skill=<技能名>` 单技能安装（所有技能均已单技能自包含） |
| 其他文件型 Agent | 安装到 `team-skills/` 后按路径读取其中的 `<技能名>/SKILL.md` |

查看可用技能包与完整列表：

```sh
python3 scripts/install.py --list
```

需要一并安装上游原版技能时，使用 `--pack core,upstream`；团队内部复用完整 Notion 流程时再显式指定 `--pack notion` 或 `--pack all`。Windows 可用 `py -3`。遇到同名文件内容不同，安装脚本会在写入前列出冲突。[手动复制](docs/getting-started.md#手动复制安装) · [升级已有安装](docs/getting-started.md#团队如何更新)

## 现有工作流参考（待重构梳理）

当前文档仍保留 V0.24 团队研发主流程作为参考，实际任务可按需选用其中部分节点，无需机械走完全部步骤；开源通用工作流与团队自用工作流将在本轮重构第 5 步统一整理。[完整工作流设计](docs/workflow.md) · [会议待办收集示例](examples/meeting-actions.md)

- **日常常用独立入口**：方案推敲（`cav-grill-me`）、跨会话决策地图（`cav-decision-map`）、通俗重讲（`cav-wait-what`）、会话交接（`cav-handoff`）、一手调研（`cav-research`）、专题导学（`cav-teach`）、论文精读与笔记（`cav-paper-assistant` → `cav-paper-note`）、PPT 制作（`cav-ppt-creator`）、正式文档（`cav-project-docs`）、技能构建（`cav-skill-builder`）。
- **团队 Notion 主流程（自用参考）**：`cav-grill-me` → `init-notion-project` → `to-notion` → `simplify` → `to-pm` → `implement`／`implement-all`／`cav-project-docs` → `to-pm` 回写（需在 Agent 中接入并授权 [Notion MCP](https://developers.notion.com/guides/mcp/get-started-with-mcp)，规则见 [notion-workspace-rules](skills/notion/notion-workspace-rules/SKILL.md)）。

## 全部 28 项技能

受 DSH 与 `agentskills.io` 规范限制，原生命令名统一为全小写英文 kebab-case（DSH 输入 `/<技能名>`，Codex 输入 `$<技能名>`）。`core/` 中标注“严格门控”的技能支持**英文简名触发**（去 `cav-` 前缀及约定缩写如 `grillme`、`dmap`、`waitwhat`）或**中文名显式点名**（如“用「方案推敲」技能…”），普通中文对话未点名时不自动触发；`cav-skill-builder` 保持仅原生命令硬显式调用。

### 1. Core · Cav 通用核心技能（开源核心，11 项）

| 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 作用 |
| --- | --- | --- | --- | --- |
| [cav-grill-me](skills/core/cav-grill-me/SKILL.md) | 方案推敲 | `grill-me` / `grillme` / `grill` | 严格门控 | 沿设计树前沿逐轮追问理清方案，顺手识别术语与关键决策（默认不写盘，结束时可选保存 `GLOSSARY.md` 与 ADR）；也可直达维护术语表与 ADR |
| [cav-decision-map](skills/core/cav-decision-map/SKILL.md) | 决策地图 | `decision-map` / `dmap` / `wayfinder` | 严格门控 | 将超单会话的大范围探索规划为跨会话决策地图与决策子项，逐次收敛直至路线清晰（支持 `.decision-map/` 本地零配置兜底） |
| [cav-wait-what](skills/core/cav-wait-what/SKILL.md) | 通俗重讲 | `wait-what` / `waitwhat` | 严格门控 | 暂停推进，补最小上下文并用平实短句与 `GLOSSARY.md` 规范词重讲上一条没听懂的回复（零写盘） |
| [cav-handoff](skills/core/cav-handoff/SKILL.md) | 会话交接 | `handoff` | 严格门控 | 压缩当前对话为带时间戳、时效警示、去重引用与建议技能的脱敏交接文档，默认存至系统临时目录 |
| [cav-research](skills/core/cav-research/SKILL.md) | 一手调研 | `research` | 严格门控 | 优先派发独立上下文后台子 Agent 查证官方文档／源码等一手来源，输出带逐条引用的 Markdown 笔记 |
| [cav-teach](skills/core/cav-teach/SKILL.md) | 专题导学 | `teach` | 严格门控 | 在独立学习工作区跨会话系统带学，维护学习使命、一手资料库、ZPD 学习记录与可交互单课讲义 |
| [cav-paper-assistant](skills/core/cav-paper-assistant/SKILL.md) | 论文精读 | `paper-assistant` | 严格门控 | 陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作笔记 |
| [cav-paper-note](skills/core/cav-paper-note/SKILL.md) | 论文笔记 | `paper-note` | 严格门控 | 将论文共读记录、讨论和指定范围阅读整理或续写为正式笔记，按存放处 README 归档维护索引 |
| [cav-ppt-creator](skills/core/cav-ppt-creator/SKILL.md) | PPT 制作 | `ppt-creator` | 严格门控 | 规划、制作与修订可编辑演示稿：简洁页标题、Excalidraw 架构图、配图排版与交付检查 |
| [cav-project-docs](skills/core/cav-project-docs/SKILL.md) | 正式文档 | `project-docs` | 严格门控 | 将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算 |
| [cav-skill-builder](skills/core/cav-skill-builder/SKILL.md) | 技能构建 | *（仅原生命令）* | 仅硬显式 | 从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效 |

### 2. Upstream · 待改造的 Matt Pocock 原版技能（10 项）

| 用途 | 技能与作用 |
| --- | --- |
| 原型与架构 | [prototype](skills/upstream/prototype/SKILL.md) 用原型检验逻辑或界面设计 · [codebase-design](skills/upstream/codebase-design/SKILL.md) 推敲深模块边界 · [improve-codebase-architecture](skills/upstream/improve-codebase-architecture/SKILL.md) 寻找架构改进点 |
| 编码与调试 | [tdd](skills/upstream/tdd/SKILL.md) 用行为测试驱动实现 · [code-review](skills/upstream/code-review/SKILL.md) 按规范和需求双轴审查变更 · [diagnosing-bugs](skills/upstream/diagnosing-bugs/SKILL.md) 诊断复杂故障与性能退化 |
| 协作与维护 | [triage](skills/upstream/triage/SKILL.md) 分类和核实待办请求 · [retro](skills/upstream/retro/SKILL.md) 复盘并改进 Agent 环境 · [setup-matt-pocock-skills](skills/upstream/setup-matt-pocock-skills/SKILL.md) 配置工程任务跟踪与领域文档 · [writing-for-agents](skills/upstream/writing-for-agents/SKILL.md) 编写技能与 Agent 指令 |

### 3. Boundary · 边界待解耦技能（过渡桶，3 项）

| 技能 | 调用方式 | 说明 |
| --- | --- | --- |
| [simplify](skills/boundary/simplify/SKILL.md) | 显式 | 用删除测试删减范围并定稿执行方案（待剥离 Notion／`to-pm` 耦合） |
| [implement](skills/boundary/implement/SKILL.md) | 显式 | 按方案、Issue 或票内步骤实现软件（源自 Matt 改写，待剥离 Notion／`to-pm` 耦合） |
| [implement-all](skills/boundary/implement-all/SKILL.md) | 显式 | 按依赖统筹整份软件方案的多任务并行实现与集成验收（源自 Matt `implement-spec` 改写，待剥离耦合） |

### 4. Notion · 团队自用套件（不推荐社区默认安装，4 项）

| 技能 | 调用方式 | 说明 |
| --- | --- | --- |
| [init-notion-project](skills/notion/init-notion-project/SKILL.md) | 显式 | 建立或补齐团队 Notion 项目主页框架 |
| [to-notion](skills/notion/to-notion/SKILL.md) | 显式 | 在 Notion 原页编写待简化的候选方案、技术决策与阶段结论 |
| [to-pm](skills/notion/to-pm/SKILL.md) | 显式 | 在 Notion 建立或维护 Issues／Milestones 双库、拆票与回写进展 |
| [notion-workspace-rules](skills/notion/notion-workspace-rules/SKILL.md) | 隐式／显式 | 承载团队 Notion 项目布局与记录写入约定（供上述 Notion 技能按需调用） |

[技能目录与产出](docs/skills.md) · [定制与贡献](CONTRIBUTING.md) · [来源与许可](SOURCES.md) · [验证记录](docs/validation.md)
