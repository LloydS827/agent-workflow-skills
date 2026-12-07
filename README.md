# Agent Workflow Skills · V0.3.0

一套可按需组合的研发与知识工作流技能集，支持 **DeepSeek Harness（DSH）**、Codex、WorkBuddy、Antigravity 及其他兼容 Agent Skills 标准的工具。

当前仓库按社区主流的**两层物理分桶（`skills/<bucket>/<skill-name>/SKILL.md`）**重构分层，全库共 **29 项技能**（含 1 项 Notion 自用约定技能），且每项技能均保持**单技能自包含**（无跨目录相对链接）：

| 分桶 | 定位 | 数量 | 安装建议 |
| --- | --- | --- | --- |
| [skills/core/](skills/core/README.md) | **自建通用技能（开源核心）**：不依赖特定项目管理工具，可跨环境直接使用 | 5 项 | **推荐默认安装**（`--pack core`） |
| [skills/upstream/](skills/upstream/README.md) | **源自 Matt Pocock 的原版技能**：保留上游英文原版（MIT 许可），后续挑核心汉化与优化 | 17 项 | 按需安装（`--pack upstream`） |
| [skills/boundary/](skills/boundary/README.md) | **边界待解耦技能（过渡桶）**：方法论通用但尚含 Notion／`to-pm` 耦合，后续解耦后迁入开源桶 | 3 项 | 过渡期按需（`--pack boundary`） |
| [skills/notion/](skills/notion/README.md) | **Notion 强绑定自用套件**：维护者／团队自用的 Notion 主页与双库工作流 | 4 项 | **仅团队自用，不推荐社区默认安装**（`--pack notion`） |

> **V0.3.0 阶段说明**：已完成第 1 步（四桶物理分层、单技能自包含与 DSH 按包安装）与第 2 步（全部 5 项 `core/` 自建通用技能盲测重构，统一全小写 `cav-*` 前缀，并彻底解耦 `cav-project-docs` 与 `cav-ppt-creator`）。后续将继续推进 `upstream/` 核心技能筛选汉化、`boundary/` 解耦及开源／自用工作流梳理。

## 安装

默认只安装**开源核心**（`core` 桶，5 项通用技能），不带入维护者个人／团队强绑定的 `notion` 套件。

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

- **日常常用独立入口**：论文精读与成稿（`cav-paper-assistant` → `cav-paper-note`）、演示稿制作（`cav-ppt-creator`）、正式项目材料（`cav-project-docs`）、新建或修订技能（`cav-skill-builder`）。
- **团队 Notion 主流程（自用参考）**：`grill-with-docs` → `init-notion-project` → `to-notion` → `simplify` → `to-pm` → `implement`／`implement-all`／`cav-project-docs` → `to-pm` 回写（需在 Agent 中接入并授权 [Notion MCP](https://developers.notion.com/guides/mcp/get-started-with-mcp)，规则见 [notion-workspace-rules](skills/notion/notion-workspace-rules/SKILL.md)）。

## 全部 29 项技能

Codex 中的显示名与下表英文调用名一致（输入 `$<技能名>`），DSH 中使用 `/<技能名>`。

### 1. Core · 自建通用技能（开源核心，5 项）

| 技能 | 调用方式 | 作用 |
| --- | --- | --- |
| [cav-project-docs](skills/core/cav-project-docs/SKILL.md) | 显式 | 将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算 |
| [cav-skill-builder](skills/core/cav-skill-builder/SKILL.md) | 显式 | 从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效 |
| [cav-paper-assistant](skills/core/cav-paper-assistant/SKILL.md) | 隐式／显式 | 陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作笔记 |
| [cav-paper-note](skills/core/cav-paper-note/SKILL.md) | 隐式／显式 | 将论文共读记录、讨论和指定范围阅读整理或续写为正式笔记，按存放处 README 归档维护索引 |
| [cav-ppt-creator](skills/core/cav-ppt-creator/SKILL.md) | 隐式／显式 | 规划、制作与修订可编辑演示稿：简洁页标题、Excalidraw 架构图、配图排版与交付检查 |

### 2. Upstream · Matt Pocock 原版技能（待筛选汉化，17 项）

| 用途 | 技能与作用 |
| --- | --- |
| 需求与决策 | [grill-with-docs](skills/upstream/grill-with-docs/SKILL.md) 澄清需求并沉淀术语与 ADR · [grilling](skills/upstream/grilling/SKILL.md) 按轮次追问关键取舍 · [domain-modeling](skills/upstream/domain-modeling/SKILL.md) 维护术语和决策记录 · [wayfinder](skills/upstream/wayfinder/SKILL.md) 梳理跨会话决策依赖 |
| 调研与设计 | [research](skills/upstream/research/SKILL.md) 查一手来源并留下带引用的研究笔记 · [prototype](skills/upstream/prototype/SKILL.md) 用原型检验逻辑或界面设计 · [codebase-design](skills/upstream/codebase-design/SKILL.md) 推敲深模块边界 · [improve-codebase-architecture](skills/upstream/improve-codebase-architecture/SKILL.md) 寻找架构改进点 |
| 编码与调试 | [tdd](skills/upstream/tdd/SKILL.md) 用行为测试驱动实现 · [code-review](skills/upstream/code-review/SKILL.md) 按规范和需求双轴审查变更 · [diagnosing-bugs](skills/upstream/diagnosing-bugs/SKILL.md) 诊断复杂故障与性能退化 |
| 协作与维护 | [triage](skills/upstream/triage/SKILL.md) 分类和核实待办请求 · [handoff](skills/upstream/handoff/SKILL.md) 交接会话 · [retro](skills/upstream/retro/SKILL.md) 复盘并改进 Agent 环境 · [teach](skills/upstream/teach/SKILL.md) 跨会话组织学习 · [setup-matt-pocock-skills](skills/upstream/setup-matt-pocock-skills/SKILL.md) 配置工程任务跟踪与领域文档 · [writing-for-agents](skills/upstream/writing-for-agents/SKILL.md) 编写技能与 Agent 指令 |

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
