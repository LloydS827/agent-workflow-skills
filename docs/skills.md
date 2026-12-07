# 技能目录

本库按职责与耦合程度分为四个物理分桶（`skills/<bucket>/<skill-name>/SKILL.md`），所有技能保持单技能自包含。每个桶下的 `README.md` 同步列出显式与隐式调用分类。

## 1. Core · Cav 通用核心技能（开源核心，7 项）

统一采用 `cav-*` 前缀，不依赖特定项目管理工具，默认通过 `--pack core` 安装（自动随附上游 MIT 许可副本）。前 6 项采用**严格门控**（支持 `/cav-xxx`、去 `cav-` 英文简名触发与中文名显式点名，禁止泛化中文口语误触）；`cav-skill-builder` 保持仅原生命令硬显式调用。详见 [core/README.md](../skills/core/README.md)。

| 要做的事 | 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 交给下一步的成果 |
| --- | --- | --- | --- | --- | --- |
| 追问理清方案并按需沉淀术语／ADR | [cav-grill-me](../skills/core/cav-grill-me/SKILL.md) | 方案推敲 | `grill-me` / `grillme` / `grill` | 严格门控 | 经设计树逐轮追问确认的共识摘要，以及用户同意后保存的 `GLOSSARY.md` 与达标 ADR |
| 跨会话梳理复杂决策依赖与迷雾 | [cav-decision-map](../skills/core/cav-decision-map/SKILL.md) | 决策地图 | `decision-map` / `dmap` / `wayfinder` | 严格门控 | 低分辨率决策地图、独立决策子项与前沿队列（未配外部 tracker 时默认 `.decision-map/`） |
| 精读并讨论论文 | [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md) | 论文精读 | `paper-assistant` | 严格门控 | 防剧透冷读路线、可见原文解构、难点手算讨论与可交接的工作笔记 |
| 整理或续写正式论文笔记 | [cav-paper-note](../skills/core/cav-paper-note/SKILL.md) | 论文笔记 | `paper-note` | 严格门控 | 按速览、阅读笔记、关键链接归档并维护索引、往返链接与阅读状态护栏的正式笔记 |
| 规划、制作或修订演示稿 | [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md) | PPT 制作 | `ppt-creator` | 严格门控 | 简洁页标题、Excalidraw 架构图与配图协调的可编辑演示稿（或大纲草稿） |
| 交付正式文字方案、报告或预算 | [cav-project-docs](../skills/core/cav-project-docs/SKILL.md) | 正式文档 | `project-docs` | 严格门控 | 排版美观、图文并茂、术语一致且外部读者可独立使用的正式文档或预算工作簿 |
| 新建或修订技能 | [cav-skill-builder](../skills/core/cav-skill-builder/SKILL.md) | 技能构建 | *（仅原生命令）* | 仅硬显式 | 单技能自包含的技能文件、调用示例与独立对照验证结果 |

## 2. Upstream · 待改造的 Matt Pocock 原版技能（13 项）

保留尚未汉化改造的上游英文原版与 MIT 许可，后续继续按批挑选汉化与优化。详见 [upstream/README.md](../skills/upstream/README.md)。

| 场景 | 项目内技能 |
| --- | --- |
| 调研与设计 | [research](../skills/upstream/research/SKILL.md) 查一手来源并留下带引用笔记 · [prototype](../skills/upstream/prototype/SKILL.md) 用原型检验逻辑或界面 · [codebase-design](../skills/upstream/codebase-design/SKILL.md) 推敲深模块接口 · [improve-codebase-architecture](../skills/upstream/improve-codebase-architecture/SKILL.md)（显式）寻找结构改进点 |
| 实现检查与调试 | [tdd](../skills/upstream/tdd/SKILL.md) 用行为测试驱动实现 · [code-review](../skills/upstream/code-review/SKILL.md) 按规范与需求双轴审查变更 · [diagnosing-bugs](../skills/upstream/diagnosing-bugs/SKILL.md) 诊断故障与性能退化 |
| 协作、学习与维护 | [triage](../skills/upstream/triage/SKILL.md)（显式）分类核实待办请求 · [handoff](../skills/upstream/handoff/SKILL.md)（显式）交接会话 · [retro](../skills/upstream/retro/SKILL.md)（显式）复盘并改进 Agent 环境 · [teach](../skills/upstream/teach/SKILL.md)（显式）组织跨会话学习 · [setup-matt-pocock-skills](../skills/upstream/setup-matt-pocock-skills/SKILL.md)（显式）配置工程 tracker 与领域文档 · [writing-for-agents](../skills/upstream/writing-for-agents/SKILL.md) 编写技能与 Agent 指令 |

## 3. Boundary · 边界待解耦技能（过渡桶，3 项）

方法论通用但当前仍包含 Notion／`to-pm` 耦合，计划在重构后续步骤完成解耦后迁入正式开源桶。详见 [boundary/README.md](../skills/boundary/README.md)。

| 要做的事 | 项目内入口 | 调用方式 | 交给下一步的成果 |
| --- | --- | --- | --- |
| 判断哪些工作值得做 | [simplify](../skills/boundary/simplify/SKILL.md) | 显式 | 经删除测试定稿的可执行范围、验收条件与延后依据 |
| 实现单项软件行为 | [implement](../skills/boundary/implement/SKILL.md) | 显式 | 指定范围的实现、测试、代码审查与可回写原任务的证据 |
| 统筹整份软件方案 | [implement-all](../skills/boundary/implement-all/SKILL.md) | 显式 | 核对原票与现状后的并行调度、集成版本与整体验收报告 |

## 4. Notion · 团队自用套件（4 项，不推荐社区默认安装）

强依赖 Notion MCP 与本团队项目主页／双库约定，仅按需通过 `--pack notion` 自用安装。详见 [notion/README.md](../skills/notion/README.md)。

| 要做的事 | 项目内入口 | 调用方式 | 交给下一步的成果 |
| --- | --- | --- | --- |
| 为项目建立 Notion 入口 | [init-notion-project](../skills/notion/init-notion-project/SKILL.md) | 显式 | Notion 项目主页和预留区域 |
| 把共识写成 Notion 方案 | [to-notion](../skills/notion/to-notion/SKILL.md) | 显式 | 可供简化的候选方案，或已回读的项目证据记录 |
| 拆解执行、回写与复盘 | [to-pm](../skills/notion/to-pm/SKILL.md) | 显式 | 从简化定稿拆出的 Issue 与 ticket、进展反馈或阶段结论 |
| 查阅 Notion 布局与写入规则 | [notion-workspace-rules](../skills/notion/notion-workspace-rules/SKILL.md) | 隐式／显式 | 团队 Notion 主页四区布局、双库结构与记录写入回读约定 |
