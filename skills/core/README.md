# Core · Cav 通用核心技能（开源核心）

本桶统一收录已完成打磨、以 `cav-` 为前缀的通用核心技能（共 7 项），不依赖特定项目管理平台，是本仓库对外开源与默认安装的核心包。各技能在项目逻辑中属同一层级、保持单技能自包含；其中衍生自上游开源项目的归属与许可详见 [SOURCES.md](../../SOURCES.md) 与 [上游 MIT 许可副本](../../licenses/mattpocock-skills-MIT.txt)（通过 `install.py` 安装 `core` 时会自动随附）。

安装方式：可通过 DeepSeek Harness（DSH，支持 `customSkillDirs` 直接挂载本目录）、`npx skills@latest add` 或 `python3 scripts/install.py <目标技能目录> --pack core` 安装。

## 仅由人显式调用（User-invoked）

设置 `disable-model-invocation: true`（DSH / Agent Skills）与 `policy.allow_implicit_invocation: false`（Codex），仅由用户点名英文技能名启动。

- **[cav-project-docs](./cav-project-docs/SKILL.md)**：将项目证据制作成排版美观、图文并茂、术语一致且收件人可独立阅读的正式文字方案、报告或预算，并完成内容与呈现检查。
- **[cav-skill-builder](./cav-skill-builder/SKILL.md)**：从使用经验或固定需求新建技能，或根据真实问题修订已有技能，并通过独立对照试验证明改进有效。

## 允许模型或人调用（Model-invoked，支持中文自然语言触发）

既可显式输入 `/<技能名>` 或 `$<技能名>`，也可直接用中文自然语言（如“帮我拷问一下方案”、“画个跨会话决策地图”、“陪读这篇论文”、“做个 PPT”）由 Agent 按 `description` 自动匹配触发。

- **[cav-decision-map](./cav-decision-map/SKILL.md)**：将超出单次会话、充满不确定性的大范围项目或探索规划为跨会话决策地图与决策子项，逐次收敛直至路线清晰（支持 `.decision-map/` 本地零配置兜底）。
- **[cav-grill-me](./cav-grill-me/SKILL.md)**：沿设计树前沿逐轮深入追问理清方案，顺手识别术语冲突与关键决策（默认不写盘，收敛后由用户决定是否保存 `GLOSSARY.md` 与 ADR）；也可直达维护术语表与 ADR。
- **[cav-paper-assistant](./cav-paper-assistant/SKILL.md)**：陪读并精读指定论文，按冷读指路、原文解构、难点手算讨论与场景迁移推进，并续写工作阅读笔记。
- **[cav-paper-note](./cav-paper-note/SKILL.md)**：将论文共读记录、讨论和指定范围的阅读整理或续写为正式阅读笔记，按存放处 README 完成归档、索引与往返链接维护。
- **[cav-ppt-creator](./cav-ppt-creator/SKILL.md)**：规划、制作和修订可编辑演示稿，贯通简洁页标题、Excalidraw 架构图与配图设计及交付检查。
