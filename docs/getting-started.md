# 开始使用

## 安装到项目或全局

按 [README 的安装说明](../README.md#安装) 把技能装进目标项目（默认仅安装 `--pack core` 12 项通用技能；软件工程项目按需加 `--pack core,coding`），再在 Agent 中打开该项目。试用修订版本时，确认选中的入口来自刚安装的目录。对于按路径读取的工具，直接要求「读取 `team-skills/<技能名>/SKILL.md`」启动。

## 手动复制安装

从 GitHub 下载并解压整个技能库。在业务项目中创建对应的技能目录，将 `skills/core/`（及按需的 `skills/coding/`）下的各个技能文件夹平铺复制到目标技能目录，并一并复制 [Matt 的 MIT 许可文件](../licenses/mattpocock-skills-MIT.txt)。安装后应能直接找到 `目标技能目录/<技能名>/SKILL.md`。已有同名文件时先比较再合并。

## 工具与触发方式

| 工具 | 调用方法与目录依据 |
| --- | --- |
| DeepSeek Harness（DSH） | 输入 `/<技能名>`（如 `/cav-grill-me`）。支持 `.dsh/skills/`、`.agents/skills/`，或直接在配置中将 `customSkillDirs` 指向本库的 `skills/core` 与 `skills/coding`。[目录规则](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) · [调用方式](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/tool-skill/README.md) |
| Codex | 输入 `$` 后按英文命令名选择技能，例如 `$cav-paper-assistant`。同名时选择来自业务项目的版本。[官方说明](https://learn.chatgpt.com/docs/build-skills) |
| WorkBuddy | 在本地项目会话中点名技能。自动发现仍需在桌面端验证，找不到时直接要求读取 `.codebuddy/skills/<技能名>/SKILL.md`。[项目配置说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project) |
| 其他文件型 Agent | 要求读取 `team-skills/<技能名>/SKILL.md` 并依照说明执行（每项技能均单技能自包含）。 |

**严格门控约定（防日常中文误触）**：除 `cav-skill-builder` 仅支持原生命令 `/cav-skill-builder` 外，其余 16 项技能同时支持：
1. 原生命令：`/cav-xxx` / `/cavsw-xxx`（DSH）或 `$cav-xxx`（Codex）；
2. 英文简名：对话中直接夹带去前缀简名（如“帮我 `grillme` 一下这个方案”、“`wait-what` 没听懂”、“帮我 `simplify` 这份计划”）；
3. 中文名显式点名：明确指明调用技能（如“用「方案推敲」技能帮我理一下…”、“启动「决策地图」技能”）。普通中文对话未点名技能时不自动触发。

## 常见独立与组合用法

- **方案推敲与五步精简**：先用 [cav-grill-me](../skills/core/cav-grill-me/SKILL.md)（「方案推敲」，简名 `grillme`）逐轮追问并按需保存 `GLOSSARY.md`／ADR；再视需要用 [cav-simplify](../skills/core/cav-simplify/SKILL.md)（「方案精简」，简名 `simplify`）按五步工作法砍掉幽灵需求、过早加速与过早自动化。可用 [会议待办示例](../examples/meeting-actions.md) 体验。
- **跨会话大型规划**：面对超出单次会话的复杂项目，使用 [cav-decision-map](../skills/core/cav-decision-map/SKILL.md)（「决策地图」，简名 `dmap`），自动沿用既有 tracker 或零配置落盘至 `.decision-map/`。
- **一手调研、通俗重讲与会话交接**：查官方规范／源码用 [cav-research](../skills/core/cav-research/SKILL.md)（`research`）；没听懂上一条用 [cav-wait-what](../skills/core/cav-wait-what/SKILL.md)（`wait-what`）零写盘重讲；切换新会话用 [cav-handoff](../skills/core/cav-handoff/SKILL.md)（`handoff`）生成脱敏交接文档至系统临时目录。
- **跨会话系统学习**：用 [cav-teach](../skills/core/cav-teach/SKILL.md)（`teach`）先确认独立学习子目录并立好 `MISSION.md`。
- **论文精读与正式笔记**：阅读讲解与难点手算用 [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md)（`paper-assistant`）；归档正式笔记或续写已有笔记用 [cav-paper-note](../skills/core/cav-paper-note/SKILL.md)（`paper-note`），按笔记存放处 README 保存与维护索引。
- **正式文档与演示稿（各自独立）**：正式文字方案／报告／预算用 [cav-project-docs](../skills/core/cav-project-docs/SKILL.md)（`project-docs`）；可编辑演示稿与 Excalidraw 架构图用 [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md)（`ppt-creator`）。需要双端同步时在上层请求中提供同一份事实源与规范术语即可。
- **软件工程闭环（需安装 `--pack coding`）**：用 [cavsw-prototype](../skills/coding/cavsw-prototype/SKILL.md)（`proto`）验证逻辑或 UI；用 [cavsw-implement](../skills/coding/cavsw-implement/SKILL.md)（`implement`／`implement-all`）实现单任务或编排整方案（协同 [cavsw-tdd](../skills/coding/cavsw-tdd/SKILL.md) 与 [cavsw-code-review](../skills/coding/cavsw-code-review/SKILL.md)）；疑难故障排查用 [cavsw-debug](../skills/coding/cavsw-debug/SKILL.md)（`debug`）。

## 团队如何更新

从新版技能库根目录运行原安装命令并加 `--check`：

```sh
python3 scripts/install.py "../我的项目/.dsh/skills" --pack core --check
```

若仅缺文件，重跑安装命令即可补齐；若有同名文件内容不同，脚本会在写入前列出冲突。此时可先装到临时空目录对比差异，保留团队定制后再合并。全部技能均已单技能自包含，不再依赖外部 `_shared/` 兄弟目录。

## 运行环境说明

调研、双轴审查与并行实现在支持子 Agent 的环境中自动派发干净上下文，不支持时降级为本地顺序只读执行。生成 Word、PPTX、表格、PDF 或 Excalidraw 图形依赖当前运行环境的文档／渲染／绘图能力；`cav-ppt-creator` 随附的 `scripts/inspect_pptx.py` 仅依赖 Python 标准库（用法见 [检查与交付](../skills/core/cav-ppt-creator/references/review-delivery.md)），`cavsw-debug` 随附的 `scripts/hitl-loop.template.sh` 仅依赖标准 Bash。
