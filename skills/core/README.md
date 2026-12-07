# Core · 自建通用技能（开源核心）

本桶收录团队自建、不依赖特定项目管理平台的通用技能，是本仓库对外开源的核心部分。每项技能均保持单技能自包含，可直接通过 DeepSeek Harness（DSH）、`npx skills@latest add` 或 `python3 scripts/install.py --pack core` 安装。

## 仅由人显式调用（User-invoked）

设置 `disable-model-invocation: true`（DSH / Agent Skills）与 `policy.allow_implicit_invocation: false`（Codex），仅由用户点名启动。

- **[cav-project-docs](./cav-project-docs/SKILL.md)**：将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算，并完成内容与呈现检查。
- **[cav-skill-builder](./cav-skill-builder/SKILL.md)**：从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效。

## 允许模型或人调用（Model-invoked）

允许 Agent 按当前任务自主选用，也可由用户直接点名。

- **[cav-paper-assistant](./cav-paper-assistant/SKILL.md)**：陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作阅读笔记。
- **[cav-paper-note](./cav-paper-note/SKILL.md)**：将论文共读记录、讨论和指定范围的阅读整理或续写为正式阅读笔记，按存放处 README 完成归档、索引与往返链接维护。
- **[cav-ppt-creator](./cav-ppt-creator/SKILL.md)**：规划、制作和修订可编辑演示稿，贯通简洁页标题、Excalidraw 架构图与配图设计及交付检查。
