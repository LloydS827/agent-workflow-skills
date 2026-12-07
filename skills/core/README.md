# Core · Cav 通用核心技能（开源核心）

本桶统一收录已完成打磨、以 `cav-` 为前缀的通用核心技能（共 12 项），不依赖特定项目管理平台，是本仓库对外开源与默认安装的核心包。各技能在项目逻辑中属同一层级、保持单技能自包含；其中衍生自上游开源项目的归属与许可详见 [SOURCES.md](../../SOURCES.md) 与 [上游 MIT 许可副本](../../licenses/mattpocock-skills-MIT.txt)（通过 `install.py` 安装 `core` 时会自动随附）。

安装方式：可通过 DeepSeek Harness（DSH，支持 `customSkillDirs` 直接挂载本目录）、`npx skills@latest add` 或 `python3 scripts/install.py <目标技能目录> --pack core` 安装。

## 调用约定（防日常中文误触）

受 DSH 与 `agentskills.io` 规范限制，原生斜杠／`$` 命令名必须为全小写英文 kebab-case（不支持 `/中文名`）。为兼顾中文可读性与低误触，本桶采用两级门控：

1. **严格门控技能（11 项，未设 `disable-model-invocation`）**：
   - **原生命令**：输入 `/cav-xxx`（DSH）或 `$cav-xxx`（Codex）。
   - **中文名显式点名**：对话中明确点名调用该技能（如“用「方案推敲」技能帮我理一下…”、“用「会话交接」整理一下”）。
   - **英文简名触发**：对话中夹带去掉 `cav-` 的英文简名或约定缩写（如“帮我 `grillme` 一下这个方案”、“`wait-what` 没听懂”、“帮我做个 `handoff`”）。
   - **禁止泛化中文自动触发**：普通中文句子里仅出现“推敲一下”“写个笔记”“调研一下”等日常词时，不自动触发。
2. **硬显式技能（1 项，`disable-model-invocation: true`）**：`cav-skill-builder` 从模型可见列表隐藏，仅限 `/cav-skill-builder` 或 `$cav-skill-builder` 启动，防止误建技能。

## 技能清单

| 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 作用 |
| --- | --- | --- | --- | --- |
| **[cav-grill-me](./cav-grill-me/SKILL.md)** | 方案推敲 | `grill-me`、`grillme`、`grill` | 严格门控 | 沿设计树前沿逐轮追问理清方案，顺手识别术语与决策（默认不写盘，收敛后可选保存 `GLOSSARY.md` 与 ADR）；也可直达维护术语表与 ADR |
| **[cav-decision-map](./cav-decision-map/SKILL.md)** | 决策地图 | `decision-map`、`dmap`、`wayfinder` | 严格门控 | 将超单会话、充满不确定性的大项目规划为跨会话决策地图与决策子项（支持 `.decision-map/` 本地零配置兜底） |
| **[cav-simplify](./cav-simplify/SKILL.md)** | 方案精简 | `simplify` | 严格门控 | 按五步工作法（质疑需求→零基删除→仅优化留存→拦截过早加速→拦截过早自动化）压出最小可执行方案与验收条件 |
| **[cav-wait-what](./cav-wait-what/SKILL.md)** | 通俗重讲 | `wait-what`、`waitwhat` | 严格门控 | 暂停推进，补最小上下文并用平实短句与 `GLOSSARY.md` 规范词重讲上一条没听懂的回复（零写盘） |
| **[cav-handoff](./cav-handoff/SKILL.md)** | 会话交接 | `handoff` | 严格门控 | 将当前对话压缩为带时间戳、时效警示、去重引用与建议技能的脱敏交接文档，默认存至系统临时目录 |
| **[cav-research](./cav-research/SKILL.md)** | 一手调研 | `research` | 严格门控 | 优先派发独立上下文后台子 Agent 查证官方文档／源码等一手来源，输出带逐条引用的 Markdown 笔记 |
| **[cav-teach](./cav-teach/SKILL.md)** | 专题导学 | `teach` | 严格门控 | 在独立学习工作区跨会话系统带学，维护学习使命、一手资料库、ZPD 学习记录与可交互单课讲义 |
| **[cav-paper-assistant](./cav-paper-assistant/SKILL.md)** | 论文精读 | `paper-assistant` | 严格门控 | 陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作笔记 |
| **[cav-paper-note](./cav-paper-note/SKILL.md)** | 论文笔记 | `paper-note` | 严格门控 | 将论文共读记录、讨论和指定范围阅读整理或续写为正式阅读笔记，按存放处 README 归档维护索引 |
| **[cav-ppt-creator](./cav-ppt-creator/SKILL.md)** | PPT 制作 | `ppt-creator` | 严格门控 | 规划、制作和修订可编辑演示稿：简洁页标题、Excalidraw 架构图、配图排版与交付检查 |
| **[cav-project-docs](./cav-project-docs/SKILL.md)** | 正式文档 | `project-docs` | 严格门控 | 将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算 |
| **[cav-skill-builder](./cav-skill-builder/SKILL.md)** | 技能构建 | *（仅原生命令）* | 仅硬显式 | 从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效 |
