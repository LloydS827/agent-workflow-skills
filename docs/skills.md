# 技能目录

本库按职责与耦合程度分为三个物理分桶（`skills/<bucket>/<skill-name>/SKILL.md`），所有技能保持单技能自包含。每个桶下的 `README.md` 同步列出调用约定与清单。

## 1. Core · Cav 通用核心技能（开源核心，12 项）

统一采用 `cav-*` 前缀，不依赖特定项目管理工具，默认通过 `--pack core` 安装（自动随附上游 MIT 许可副本）。前 11 项采用**严格门控**（支持 `/cav-xxx`、去 `cav-` 英文简名触发与中文名显式点名，禁止泛化中文口语误触）；`cav-skill-builder` 保持仅原生命令硬显式调用。详见 [core/README.md](../skills/core/README.md)。

| 要做的事 | 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 交给下一步的成果 |
| --- | --- | --- | --- | --- | --- |
| 追问理清方案并按需沉淀术语／ADR | [cav-grill-me](../skills/core/cav-grill-me/SKILL.md) | 方案推敲 | `grill-me` / `grillme` / `grill` | 严格门控 | 经设计树逐轮追问确认的共识摘要，以及用户同意后保存的 `GLOSSARY.md` 与达标 ADR |
| 跨会话梳理复杂决策依赖与迷雾 | [cav-decision-map](../skills/core/cav-decision-map/SKILL.md) | 决策地图 | `decision-map` / `dmap` / `wayfinder` | 严格门控 | 低分辨率决策地图、独立决策子项与前沿队列（未配外部 tracker 时默认 `.decision-map/`） |
| 按五步工作法精简方案并定验收 | [cav-simplify](../skills/core/cav-simplify/SKILL.md) | 方案精简 | `simplify` | 严格门控 | 五步诊断摘要（含幽灵需求、试删加回信号、复杂度转移与过早加速/自动化拦截）或可直接执行的精简定稿 |
| 暂停并用大白话重讲没听懂的回复 | [cav-wait-what](../skills/core/cav-wait-what/SKILL.md) | 通俗重讲 | `wait-what` / `waitwhat` | 严格门控 | 补齐最小上下文、沿用 `GLOSSARY.md` 的平实短句重述（零写盘） |
| 把当前会话交接给新 Agent | [cav-handoff](../skills/core/cav-handoff/SKILL.md) | 会话交接 | `handoff` | 严格门控 | 存放在系统临时目录、带时间戳警示与建议技能清单的脱敏交接文档 |
| 基于一手来源调研问题 | [cav-research](../skills/core/cav-research/SKILL.md) | 一手调研 | `research` | 严格门控 | 由独立上下文核查官方文档／源码后沉淀的带逐条引用 Markdown 研究笔记 |
| 跨会话系统学习新技能或概念 | [cav-teach](../skills/core/cav-teach/SKILL.md) | 专题导学 | `teach` | 严格门控 | 独立学习工作区：`MISSION.md`、`RESOURCES.md`、ZPD 学习记录、可交互单课讲义与速查卡 |
| 精读并讨论论文 | [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md) | 论文精读 | `paper-assistant` | 严格门控 | 防剧透冷读路线、可见原文解构、难点手算讨论与可交接的工作笔记 |
| 整理或续写正式论文笔记 | [cav-paper-note](../skills/core/cav-paper-note/SKILL.md) | 论文笔记 | `paper-note` | 严格门控 | 按速览、阅读笔记、关键链接归档并维护索引、往返链接与阅读状态护栏的正式笔记 |
| 规划、制作或修订演示稿 | [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md) | PPT 制作 | `ppt-creator` | 严格门控 | 简洁页标题、Excalidraw 架构图与配图协调的可编辑演示稿（或大纲草稿） |
| 交付正式文字方案、报告或预算 | [cav-project-docs](../skills/core/cav-project-docs/SKILL.md) | 正式文档 | `project-docs` | 严格门控 | 排版美观、图文并茂、术语一致且外部读者可独立使用的正式文档或预算工作簿 |
| 新建或修订技能 | [cav-skill-builder](../skills/core/cav-skill-builder/SKILL.md) | 技能构建 | *（仅原生命令）* | 仅硬显式 | 单技能自包含的技能文件、调用示例与独立对照验证结果 |

## 2. Coding · CavSW 软件工程技能（开源可选，5 项）

统一采用 `cavsw-*` 前缀，与通用核心物理隔离，按需通过 `--pack coding` 安装（自动随附上游 MIT 许可副本）。全部采用严格门控（支持 `/cavsw-xxx`、英文简名与中文名显式点名）。详见 [coding/README.md](../skills/coding/README.md)。

| 要做的事 | 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 交给下一步的成果 |
| --- | --- | --- | --- | --- | --- |
| 用行为测试驱动实现 | [cavsw-tdd](../skills/coding/cavsw-tdd/SKILL.md) | 测试驱动 | `tdd` | 严格门控 | 经确认接缝上的红→绿垂直切片测试与最小实现代码 |
| 双轴审查代码变更 | [cavsw-code-review](../skills/coding/cavsw-code-review/SKILL.md) | 代码审查 | `code-review` / `review` | 严格门控 | 独立并排的 `## Standards`（规范＋异味）与 `## Spec`（需求）审查报告 |
| 诊断复杂故障与性能退化 | [cavsw-debug](../skills/coding/cavsw-debug/SKILL.md) | 故障诊断 | `debug` / `diagnose` / `diagnosing-bugs` | 严格门控 | 紧致可报红复现回路、根因假设验证、正确接缝回归测试、修复与清理记录 |
| 构建可抛弃原型验证设计 | [cavsw-prototype](../skills/coding/cavsw-prototype/SKILL.md) | 原型验证 | `prototype` / `proto` | 严格门控 | 单文件可双击逻辑 HTML 演示或同路由多变体 UI 原型，及临时分支存档指针 |
| 实现单任务或统筹整份软件方案 | [cavsw-implement](../skills/coding/cavsw-implement/SKILL.md) | 任务实现 | `implement` / `implement-all` | 严格门控 | 单任务／集成版本的实现、测试、双轴审查与可回到原任务的验收证据 |

## 3. Notion · 团队自用套件（4 项，不推荐社区默认安装）

强依赖 Notion MCP 与本团队项目主页／双库约定，仅按需通过 `--pack notion` 自用安装。详见 [notion/README.md](../skills/notion/README.md)。

| 要做的事 | 项目内入口 | 调用方式 | 交给下一步的成果 |
| --- | --- | --- | --- |
| 为项目建立 Notion 入口 | [init-notion-project](../skills/notion/init-notion-project/SKILL.md) | 显式 | Notion 项目主页和预留区域 |
| 把共识写成 Notion 方案 | [to-notion](../skills/notion/to-notion/SKILL.md) | 显式 | 可供简化的候选方案，或已回读的项目证据记录 |
| 拆解执行、回写与复盘 | [to-pm](../skills/notion/to-pm/SKILL.md) | 显式 | 从简化定稿拆出的 Issue 与 ticket、进展反馈或阶段结论 |
| 查阅 Notion 布局与写入规则 | [notion-workspace-rules](../skills/notion/notion-workspace-rules/SKILL.md) | 隐式／显式 | 团队 Notion 主页四区布局、双库结构与记录写入回读约定 |
