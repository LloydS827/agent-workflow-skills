# 开始使用

## 打开业务项目

按 [README 的安装说明](../README.md#安装)把技能装进目标项目，再在 Agent 中打开这个项目。试用修订版本时，确认选中的入口来自刚安装的目录。对于按路径读取的工具，用「读取 `team-skills/<技能名>/SKILL.md`」启动，相互调用的技能也从同一目录读取。下文给出的是技能名。

做需求追问与方案澄清可以直接使用 [cav-grill-me](../skills/core/cav-grill-me/SKILL.md)（中文名「方案推敲」；支持 `/cav-grill-me`、英文简名如“帮我 `grillme` 一下这个方案”，或中文显式点名“用「方案推敲」技能…”；默认不改本地文档，收敛后由你决定是否保存 `GLOSSARY.md` 与 ADR）。需要跨会话推进多个相互依赖的决定时选 [cav-decision-map](../skills/core/cav-decision-map/SKILL.md)（中文名「决策地图」，英文简名 `decision-map`／`dmap`；优先使用目标工程已配置的 tracker，未配置时自动使用本地 `.decision-map/` Markdown 目录）。普通中文对话未点名技能时不会自动触发 `core/` 技能。要访问 Notion，先在 Agent 中启用 Notion 插件或配置 Notion MCP，并完成工作区授权。告诉 Agent 页面名称即可开始查找，有现成链接也可直接用。新项目优先使用你指定的父页，其次沿用当前业务项目的位置约定。

## 手动复制安装

从 GitHub 下载并解压整个技能库。在业务项目中创建 README 对应的技能目录，将需要使用的分桶（推荐默认仅复制 `skills/core/` 下的各个技能文件夹；软件工程项目按需加拷 `skills/coding/`；自用 Notion 套件再复制 `skills/notion/`）平铺复制到目标技能目录。复制 `core/` 或 `coding/` 中的技能时，一并将 [Matt 的许可文件](../licenses/mattpocock-skills-MIT.txt) 放到目标目录下。安装后应能直接找到 `目标技能目录/<技能名>/SKILL.md`。已有同名内容先比较，保留团队的修改。

## 工具与调用

| 工具 | 调用方法与目录依据 |
| --- | --- |
| Codex | 输入 `$` 后按英文调用名选择技能，例如 `$cav-paper-assistant`。同名时选择来自业务项目的版本。[官方说明](https://learn.chatgpt.com/docs/build-skills) |
| WorkBuddy | 在本地项目会话中点名技能。自动发现仍需在桌面端验证，找不到时直接要求读取 `.codebuddy/skills/to-notion/SKILL.md`。[项目配置说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project) |
| DeepSeek Harness（DSH） | 输入 `/<技能名>`（如 `/cav-paper-note`）。支持 `.dsh/skills/`、`.agents/skills/`，或直接在配置中将 `customSkillDirs` 指向本库的 `skills/core`。[目录规则](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md) · [调用方式](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/tool-skill/README.md) |
| 其他文件型 Agent | 要求读取 `team-skills/to-notion/SKILL.md` 并依照说明执行，配套技能与共享参考也从同一目录读取。 |

## 从讨论走到执行安排

可使用[会议待办练习](../examples/meeting-actions.md)的输入，或换成真实项目的讨论结论。把下面方括号中的内容换成你的项目与需求。

> 请使用安装在这个业务项目里的技能。先用 cav-grill-me 确认第一版的目标与验收条件（并在确认后按需保存术语表与 ADR），再依次用 init-notion-project、to-notion、cav-simplify、to-pm，将方案和执行安排写入 [目标父页或已有主页]，项目名为 [名称]。已有共识和材料如下：[内容]。重大取舍交给我决定。最后返回实际入口、最终保留的范围和仍待验证的事项。

已有项目复用原主页。已明确需求可跳过澄清，已有候选方案从 cav-simplify（中文名「方案精简」，简名 `simplify`）开始；能核实该版本经 cav-simplify 定稿时，直接用 to-pm 拆票。初始化仅预留区域，to-pm 在需要时建立或复用里程碑与 Issues 数据库。详情见[工作流设计](workflow.md)。

## 推进一个已领取的任务

- **软件实现与整方案编排**　使用 [cavsw-implement](../skills/coding/cavsw-implement/SKILL.md)（中文名「任务实现」，简名 `implement`／`implement-all`，需安装 `--pack coding`）。单任务示例：「请用 implement 领取 QUEUE-017 的第一步，交付提交、测试与审查证据」；整方案示例：「请用 implement-all 执行这份已定稿的方案；只需梳理顺序时可说‘这轮只给执行安排’」。配套可选 [cavsw-tdd](../skills/coding/cavsw-tdd/SKILL.md)（测试驱动）、[cavsw-code-review](../skills/coding/cavsw-code-review/SKILL.md)（代码审查）、[cavsw-debug](../skills/coding/cavsw-debug/SKILL.md)（故障诊断）与 [cavsw-prototype](../skills/coding/cavsw-prototype/SKILL.md)（原型验证）。
- **一手调研**　使用 [cav-research](../skills/core/cav-research/SKILL.md)（中文名「一手调研」，简名 `research`），给出问题和要支撑的决定，优先由独立上下文核查官方文档／源码并保留逐条引用。
- **通俗重讲与会话交接**　上一条回复没听懂时用 [cav-wait-what](../skills/core/cav-wait-what/SKILL.md)（「通俗重讲」，简名 `wait-what`／`waitwhat`）零写盘重述；需要切换新会话时用 [cav-handoff](../skills/core/cav-handoff/SKILL.md)（「会话交接」，简名 `handoff`）生成脱敏交接文档存至系统临时目录。
- **专题导学**　跨会话系统学一项新技能时用 [cav-teach](../skills/core/cav-teach/SKILL.md)（「专题导学」，简名 `teach`），先确认独立学习目录并立好 `MISSION.md`。
- **正式材料**　读取 [cav-project-docs](../skills/core/cav-project-docs/SKILL.md)，给出读者、用途、已有依据和格式要求。
- **演示稿**　读取 [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md)，给出受众、汇报目的、资料、页数或时长，以及交付格式和位置。例如「请用 cav-ppt-creator，根据这些资料制作面向技术评审的 8 页可编辑 PPTX，保存到项目交付目录，并检查内容、版式和可编辑性」。只讨论大纲时明确说明；续改时提供当前文件及修改要求。

完成后可这样交回结果：

> 请用本项目安装的 to-pm，根据 [证据与反馈] 更新 [项目及 Issue 编号] 中的原记录。保留人工备注和其他未完成步骤。说明哪些完成条件已有证据，哪些仍待验证。

## 从论文共读到正式笔记

阅读讲解、论文解构和继续讨论用 [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md)。准备阶段性归档或整理已有草稿时，用 [cav-paper-note](../skills/core/cav-paper-note/SKILL.md)，提供共读材料和笔记存放位置。

> 请用 cav-paper-note，将这篇论文的共读记录整理成正式阅读笔记。先读取 [笔记存放位置] 的 README，按其中约定保存并维护索引。已有笔记是 [文件或链接]，保留我的原话、图片和手动批注，只整理我们实际读过、讨论过的范围。

笔记按速览、阅读笔记和关键链接组织。“我的结论”记录读者已表达或确认的判断，作者主张、AI 重建和场景假设在正文中标明。后续有新认识时，从已有笔记续写相关主题，核对保存结果和索引。在线笔记按本次请求与存放处 README 使用对应工具，具体平台及权限取决于运行环境。

## 团队如何更新

从新版技能库的根目录运行原安装命令，加上 `--check`。例如 DSH 项目可执行 `python3 scripts/install.py "../我的项目/.dsh/skills" --pack core --check`（Codex 项目把目录换成 `.agents/skills`，安装多包时传入相同的 `--pack`）。检查只读取文件。若只是缺失文件，重跑安装命令就会补齐。若有同名文件内容不同，脚本会在写入前列出冲突。

有冲突时，先把新版安装到一个临时空目录，将差异与业务项目的已安装版本比较。保留团队定制，合并希望采用的改动，确认上游已删除的文件是否也应在项目中移除。用原来的试用请求复验后，在业务仓库中记录此次更新。安装器只补文件，其他组件和旧文件由项目维护者决定是否保留。

V0.21 起，整份软件方案改用 `$implement-all`，单张 Issue 或票内步骤继续用 `$implement`。从 V0.2 升级时，先核对新入口已安装，再将旧版 `implement-spec/` 移到技能目录之外备份，并更新团队提示中的调用名。

正式文档技能统一叫 `project-docs`。曾单独安装 `formal-project-docs` 的成员，在核对新版后把旧目录移到技能目录之外备份，并将个人调用改为 `$project-docs`。

现在全部技能均已改为**单技能自包含**（不再依赖外部 `_shared/` 兄弟目录）。仅支持单技能上传的客户端直接上传对应技能文件夹即可；若团队自用 Notion 套件，需将 `notion-workspace-rules` 与 `init-notion-project`／`to-notion`／`to-pm` 一并安装。可读本地项目时，仍优先采用 README 中的按包安装或 DSH `customSkillDirs` 挂载方式。

## 运行环境

Notion 写入需要页面、数据库、关系和视图的相应权限。缺少写入能力时交付标明状态的草案。研究、审查与并行实现按各自方法使用子 Agent；实现还需代码执行、测试和版本管理工具。生成 Word、演示文稿、表格或 PDF 时，需要相应的制作与渲染工具。本机安装、云端安装和按路径读取是三种不同的使用条件，分别验证。

`cav-ppt-creator` 提供内容规划、视觉设计与交付检查的方法，实际制作使用当前环境的演示文稿能力（如 `presentations`），技术架构图可优先配合 Excalidraw 等绘图插件。本地文件任务通过可用的工作区依赖工具定位运行库，生成配图时还需图像生成能力。随附的 `scripts/inspect_pptx.py` 仅依赖 Python 标准库，可盘点原生文字与对象数量、核对名称覆盖；视觉和可编辑性检查还需查看实际交付物。运行示例见[检查与交付](../skills/core/cav-ppt-creator/references/review-delivery.md)。
