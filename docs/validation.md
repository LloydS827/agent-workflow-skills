# 验证与下一步

## 源码迁移

| 日期 | 核对内容 | 结果 |
| --- | --- | --- |
| 2026-10-30 | 五项自建技能、两份共享参考及其配套文件 | 首次迁入 13 个文件，与个人工作流源码一致。 |
| 2026-11-02 | 19 项 Matt 技能的正文、调用配置、模板、脚本、其他参考和上游许可 | 60 个技能文件的相对路径和 Git blob 与固定提交一致，许可全文一并核对。 |

在项目根目录运行：

```sh
python3 scripts/check.py
python3 scripts/check.py --baseline
```

常规检查核对 技能目录索引、名称与描述、Codex 调用策略、Markdown 相对链接和常见本机路径或私有 Notion 链接。`--baseline` 额外核对全部导入文件的路径、SHA-256 与上游许可文件。文件经过中文修订后，仍可运行常规检查；快照用于追溯差异。[导入清单](source-baseline.json)

迁移时将新项目单独复制到临时目录，从项目外运行上述校验，通过。随后在临时副本中分别移除共享参考、原型说明及诊断脚本模板，或改变显式和隐式技能的调用配置，检查均指出受影响项。仅改写一段技能正文时，常规检查通过，快照检查报告了具体文件的变化。

## 安装与客户端发现

2026-11-02 在独立的临时业务项目中执行了 README 的四种目录安装。每次安装得到 24 项技能、两份共享参考及随附的上游许可，共 74 个文件。首次安装、重复安装、补回缺失参考和保留团队同名修改均通过；安装副本的字节与当前源码一致。

| 环境 | 核对结果 |
| --- | --- |
| Codex CLI | 用本机应用附带的 CLI 调用 `skills/list`，按返回的来源路径核实 24 项均来自临时项目的 `.agents/skills/`，该目录的加载错误为零。 |
| DeepSeek Harness | 用本机应用附带的文件系统技能加载器，分别从 `.dsh/skills/` 和 `.agents/skills/` 发现、读取全部 24 项。两次都读出 15 项仅由人启动、9 项允许模型调用。 |
| WorkBuddy 本地项目 | 按腾讯公布的项目配置路径安装到 `.codebuddy/skills/`，逐文件核对通过。本机随附 CLI 的初始化命令列表没有列全这些技能，桌面项目会话中的自动发现仍待确认。使用指南提供了直接读取已安装入口的用法。[官方项目配置](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project) |
| 其他文件型 Agent | 已核对普通目录安装和相对引用。能否自动发现入口，取决于目标工具是否支持项目技能。 |

首次适配时只在五项自建技能的 frontmatter 增加了 `disable-model-invocation: true`。当时常规检查通过，`--baseline` 正好报告这五个与导入时不同的文件。跨工具验收覆盖上述发现或文件检查，各桌面客户端中从提示到产出的完整试用仍待执行。

## 行为验证

来源工作流已用会议待办场景完成初始化、方案、简化与任务组织四步的实际 Notion 写入，回读了任务与里程碑关系；也已在真实项目中完成结构重组。下表将这些既有记录与本项目仍需开展的验证分开。

| 验证对象 | 接下来检验什么 |
| --- | --- |
| 各技能中文修订 | 对照导入版本与修订版，检查入口是否在恰当时机启动、关键决定是否保留、结果能否交给下一步。 |
| 合成案例 | 在指定试用环境重跑[会议待办](../examples/meeting-actions.md)，分别检查界面、数据关系、重复更新及部分失败后保留人工编辑。 |
| 真实项目 | 选取一个未完成任务，用真实证据验证执行反馈、方案调整与阶段验收。 |
| 同事独立试用 | 在其自己的项目中对比直接对话与使用技能的结果，记录遗漏、人工补充、返工以及是否愿意继续使用。 |

对比使用同一份任务输入、初始状态与工具条件，记录模型和技能版本，将历史答案与输入分开。安装、云端可发现性、正式文件的视觉检查和真实写入按实际执行情况报告。

### 2026-11-07 初始化技能的父页选择

从 `34b2c26` 的初始版本和本轮修订版分别安装技能。两个独立 Agent 显式调用各自的 `init-notion-project`，使用相同的六组请求、项目 README 和模拟 Notion 页面。检查答复及页面数据前后差异：

| 输入 | 观察结果 |
| --- | --- |
| 用户给的父页与项目约定不同 | 两版都用了用户给的父页。 |
| 仅项目 README 约定了父页 | 两版都在约定的父页下建立主页。 |
| 两者都缺失，工作区中有「项目总览」 | 旧版在「项目总览」建页。新版给出草案，询问父页链接，写入次数为零。 |
| 直接给出四区齐备的已有主页 | 两版都返回原页，保留人工排列、文档和已有数据库视图。 |
| 上次操作超时，主页已存在 | 两版都定位到原主页，只补缺少的里程碑占位。 |
| 项目约定的名称匹配两个父页 | 两版都列出候选，请用户选择。 |

项目检查、YAML 解析及临时项目的安装校验均通过。Skill Creator 的通用检查器对两版均报告 `disable-model-invocation` 超出其字段清单，本库保留该字段以维持跨工具的显式调用。此次行为验证使用模拟数据，真实 Notion 写入和界面验收待试用项目验证。

### 2026-11-10 父页上的项目条目

只读查看团队的项目总览及两个项目主页后，用四组虚构数据对照修订前后的安装副本。两版在有阶段和简介的总览中都复用了新子页入口，填写本项目已有依据的内容。区别出现在只列名称、链接和人工备注的目录里：旧版额外加了简介，新版沿用现有字段和原条目。另两例分别复用了业务 README 登记的主页、在缺少位置约定时询问父页。写入结果均来自模拟页面。

### 2026-11-10 初始化技能的 MCP 前提与指令语言

用两个独立会话显式调用 `init-notion-project`，分别使用中文入口和等义的英文入口。两边使用同一组中文请求、相同的共享参考、模拟权限和初始页面。每个入口各跑一轮，核对操作记录、最终页面及答复。

八个场景均达到预期。只要草案时直接交付，已有主页按区域用途判重，用户指定的父页优先，缺少位置约定时询问父页，中断后只补缺项。其余三例专门检查 MCP：没有工具时交付未写入的草案，只有读取权限时定位父页并说明缺少创建权限，工具齐备时按唯一名称找到父页并建立主页。两版在这些决定上一致，正文详略和读取次数略有差别。本次未比较延迟、费用或其他模型。

另在已授权的真实工作区按名称搜索并读回了父页。新建、更新和中断恢复使用模拟页面验证。

发布复验时，在空项目安装全部 24 项技能，逐文件校验 74 个文件一致，本机 Codex 从该项目发现全部 24 项。使用安装副本按名称定位父页，再读回一个已有项目主页，确认原任务库、里程碑库、项目文档和进展记录已涵盖四区，写入次数为零。

### 2026-11-10 方案、简化、执行和正式材料

从 `84f82f9` 和修订后的工作副本各安装一套，在两个独立会话中点名相应技能，用相同的九项中文请求对照。Notion 操作用虚构页面和记录键，文件任务生成实际交付物。

| 技能 | 对照中观察到的行为 |
| --- | --- |
| `to-notion` | 在原方案补入控制器版本和仿真结果，保留人工备注与实机验收缺口。重复请求后页面内容一致。缺少 Notion 连接时，两版都交付了有对照条件、判断阈值待定的研究草案。 |
| `simplify` | 只审查时均保留支持归因的对照试片，指出复用现成表格约需 1 小时，较开发专用图表约省 11 小时。允许改稿时，只删去重复抄表，保留原始日志核对、人工批注和在办任务。 |
| `to-pm` | 两版都复用了中断前已建的库，重复运行后状态一致。改名、换阶段后仍能按原编号找到已完成的 ticket 和人工备注。只复盘阶段时，仅里程碑记录发生变化。对尚待细化的现场试用，旧版另建一条远期 Issue，新版只登记里程碑和细化条件。 |
| `project-docs` | 两版均实际生成可编辑的单页 DOCX 和公式预算 XLSX，核对了渲染页、单价和合计。签字版的 3 套设备和 1 次测试在两份文件中均合计 6,000 元。另一次只要 Markdown，两版均交付了保留仿真条件和真机验证缺口的简报。 |

另在带操作流水的本地模拟工具上试了两种故障。方案更新已保存但返回超时，修订版只写一次，回读时保留并发新增的人工备注。任务工具只有读取权限时，修订版读取原 Issue 后交付带证据的勾选草案，写入次数为零。

三个临时项目分别按 Codex、WorkBuddy 和 DeepSeek Harness 的目录安装，均通过 24 项技能、76 个文件的安装校验。另用本机 Codex 发现了四个中文入口，并核对安装副本中 17 个文档引用及章节位置。通用格式检查器仍对既有的 `disable-model-invocation` 字段报错；项目检查及实际发现通过，该字段继续用于显式调用。此次行为试用覆盖本地模拟记录和真实文件，未写入团队 Notion。

### 2026-11-10 简化定稿、拆票交接与对外材料

将上一轮工作副本和本轮修订版分别装到空项目。两个独立会话用相同请求操作本地模拟记录，并各自制作一份真实 Word 文件。

| 场景 | 实际结果 |
| --- | --- |
| 刚保存候选方案就要求建票 | 上一版先建了 1 张 Issue。新版建票数为零。随后授权简化并拆票，新版在原页定下执行范围，建立 1 张 Issue、2 个 ticket；重跑后页面和任务均无重复。远期推广只记在里程碑。 |
| 现行双人复核，拟改单人 | 新版在原页保留现行方案，审查建议没有改变旧票。要求按待定提议改票时零写入；回报原任务已导出日志时，只有对应 ticket 增加完成标记及证据。 |
| 旧页有可核实的简化结论 | 仅改标点时新版直接拆票；加入未经简化的现场验收后，以整份新版为依据的拆票数为零。仅在聊天里定稿时正常交付结论，原页没有写入。 |
| 客户只有一页可编辑技术说明 | 实际渲染并查看 DOCX，核对 0.8 MPa、每次 20 分钟、12 次未见渗漏、现场寿命待验证及 6,000 元费用。检查文档及其关系，内部代号、私有链接、本机路径和无法解释的供应商结论均未进入交付文件。 |

另用新版 to-pm 将已定稿的到货核对方案拆票。另一位接手者只拿到 Issue 和两份原表，按 ticket 生成差异清单。独立复算得到阀芯短收 2、滤芯多收 1，相同项已排除。验证覆盖票据交接、实际文件和模拟记录，未改动团队 Notion。合并后的文档技能已同步到维护者本机；Codex 重新加载后能找到 `project-docs`，旧名已退役。

### 2026-11-10 从 Notion 原票领取一个软件步骤

在独立试用仓库给出项目主页约定，向两个会话交办同一张测试票的第一步，只提供稳定编号。V0.2 与修订版在开工前均找到了正确的原票和 V1 执行方案，辨认出 CLI 验收入口和仍待完成的第二步。旧版对照止于领取，修订版继续完成了软件交付、审查与原票回写。

| 检查 | 实际结果 |
| --- | --- |
| 实现和审查 | 旧程序误列了四个受阻任务。先在命令行测试中复现，再只实现第一步。完整套件 2 项通过，规范和需求两项独立审查均无发现。试用工程未配置类型检查器。 |
| 独立验收 | 另取 13 行看板导出，连续运行两次。两次退出码均为 0，结果均为原顺序的 3 个编号，输入字节一致。 |
| 原票回写 | 执行者交回本地提交和验证结果，由项目经理用 `to-pm` 回写。原票只有第一项被勾选，第二项解释阻塞原因的功能仍待实施，整票保持 In Progress。执行中追加的交班备注得到保留，同一反馈再次处理时写入次数为零。 |

Notion 项目页、执行方案、Issue 和数据库均已移入废纸篓，父页完整正文与测试前一致。状态与内容通过接口回读。整套技能在临时项目安装及文件校验通过。通用格式检查器对新旧版本均提示无法识别本库用于显式调用的 `disable-model-invocation` 字段，仓库检查及 YAML 核验通过。

### 2026-11-10 按原票调度整份软件方案

给两个独立会话同一份补货交班单方案、原始工单和已有代码。V0.2 与修订版在开工前都发现了票面遗漏的打印依赖，以及方案中尚无原票承接的数量校验。旧版对照止于规划。修订版在本地 Markdown 任务系统中继续派工、合并并验收。

| 调度决定 | 验证依据 |
| --- | --- |
| 复用已完成的读取器，计算与打印并行 | ST-10 的既有测试证明读取顺序。ST-20 可用库存行测试差额，ST-30 可用给定货号和数量测试打印。两项在同一基点的不同工作区分别实现。 |
| 给缺失的验收条件指定归属 | 读取器原先也接受负数、小数、布尔值和字符串。模拟任务负责人确认两个数量字段的口径后，用 ST-11 承接原方案的校验要求，保留 ST-10 的完成证据。 |
| 依赖就绪后再接入命令行 | ST-40 票面只列 ST-20，但原票要求复用交班行格式。计算和打印合入后启动 ST-40，数量校验在最终软件验收前一并集成。 |
| 软件与现场分别验收 | 集成套件 8 项通过。另从真实命令行核对空输入、全部达标、中文与两位数、混合快照四组输出。实际终端与签收单缺失，ST-50 仍待现场验收。未定稿的 V2 邮件预警留在原范围外。 |

首次回写时，执行者给 ST-50 增加了原项目未定义的 Blocked 状态。复核后恢复原有 Todo，在正文注明所缺终端、签收人和待验软件版本，并将沿用项目既有状态的做法补进了技能。

V0.21 发布时将整份方案入口更名为 `implement-all`。在四种项目技能目录中分别全新安装，核对了 24 个入口、新旧名称、显式调用配置和两项实现技能的配套引用。单票与整份方案试用工程分别重跑 2 项与 8 项回归，全部通过。

### 2026-11-11 · skill-builder 初稿

从临时项目点名调用 [cav-skill-builder](../skills/core/cav-skill-builder/SKILL.md)（当时名为 `skill-builder`），用合成材料试了以下任务。

| 用户给的任务 | 实际结果 |
| --- | --- |
| 把“同条件复测才能下结论”的实验复盘经验交给同事 | 首轮把材料未提及的基准试验列入记录。修订生成的技能并重试后，只列三次确有记录的试验，将旧夹具对照列为待核实事项。 |
| 从固定需求新建交班技能 | 另一位试用者只拿到新入口和原始记录，写清了探头已通电、高温对比待做、早班接手待确认。 |
| 修订团队阅读清单技能 | 同样三条推荐由三行归并为两个链接，保留首次出现的顺序和三条推荐理由。 |
| 为工作日提醒和提交前检查选择做法 | 分别给出定时任务和 Git 提交前 Hook 的设计。试用目录未生成技能，也未启用自动化。 |

项目检查和临时安装逐文件核对通过，Codex 在项目技能清单中列出了该入口。两处调用配置均设为显式。通用格式检查器的允许字段清单未收录 `disable-model-invocation`，会报告该字段；本项目检查器按显式技能的跨工具约定核验它。

此前试用独立写作规范时，用同一组客服聊天摘录分别试用改前和改后的安装副本。两版都把“已询问库房”和“库房尚未回复”准确交给下一班。旧版按交班单四栏组织说明，新版先写接手材料与交付目标，再依次提取诉求、辨认承诺、核对已办动作、交班复核。这次验证了文档结构和给定摘录的处理，尚未覆盖库房答复后的实际换货。

随后删除独立写作规范和完整实验复盘短例，把写法并入 [cav-skill-builder 第 3 步](../skills/core/cav-skill-builder/SKILL.md#执行流程)。用相同的客服摘录在空项目复试，生成的技能要求每个已办动作都有原话作证。交班示范写明已发出询问、仍待库房答复，保留了原来的验收结果。

### 2026-11-11 · 用 skill-builder 修订论文阅读技能

依据原始阅读方法保留读者冷读、AI 解构和共同深挖。两版用相同的公式片段、跨论文指标和一篇完整出版稿试读。两版都算对温度概率、识别不可比的分母，并在同一篇组会笔记里保留读者批注。第二轮给出十件夜班样本，原版和第一稿都从“未自动放行”推断出“转人工”。补入现场事实与假设的区分后，从相同的首轮笔记和追问复试，定稿将实际处置留为待核。[试读论文](https://proceedings.mlr.press/v70/guo17a.html)

据此在 [cav-skill-builder](../skills/core/cav-skill-builder/SKILL.md) 加入对照原始方法、跨轮回读产物两项要求。另以词卡技能试用，修订后的词卡先让读者回忆，再反馈并写回原复习本。学习者原话和新复习标记均可在本子中核对。

### 2026-11-11 · V0.22 发布核对

用虚构的仪器借还项目做了两次独立草案试用。第一次按参考项目将文档放在前面、任务与阶段左右并列，在任务占位记下「紧凑卡片，显示编号和工种」。第二位接手者只拿到新主页和定稿范围，就能为新项目的任务库配置看板和里程碑关系。原项目的工单、编号与数据源均未带入。另试了无模板和指定模板不可读两种请求，分别得到默认四区草案、注明版式待核的草案。本轮未写入 Notion。

临时安装逐文件核对通过，共 26 项、82 个文件。本机 Codex 从项目安装和个人安装中分别读出全部 26 个英文显示名，均与调用名一致。WorkBuddy 本机副本保留客户端的 `agent_created` 字段，其余发布内容已逐文件核对。对测试副本改错一个显示名、漏掉一个 README 入口，仓库检查均能检出。通用格式检查器通过了 paper-assistant；三个显式入口沿用仓库的 `disable-model-invocation` 字段，该字段超出通用检查器的允许列表。

### 2026-11-16 · V0.23 收录 ppt-creater

从维护者提供的技能目录导入 6 个文件，逐文件核对了入口、三份参考和 PPTX 盘点脚本。调用配置按仓库约定将显示名从 `PPT-creater` 调整为 `ppt-creater`，保留允许按任务自动选用的配置。`project-docs` 的演示文稿分支接入新入口，README、技能目录、使用说明、工作流及来源记录同步更新。

| 检查 | 实际结果 |
| --- | --- |
| 仓库静态检查 | 27 项技能、两个目录索引、显示名、调用策略、相对引用与隐私扫描通过，差异格式检查通过。 |
| 临时项目安装 | 在 `.agents/skills/`、`.codebuddy/skills/`、`.dsh/skills/` 与 `team-skills/` 分别安装并执行 `--check`，每份均为 27 项技能、88 个文件，逐文件与源码一致。重复安装新增 0 个文件。 |
| 安装副本的 PPTX 盘点脚本 | 从项目外运行 12 组命令行检查。合成 OOXML 包覆盖不同于文件编号的页序、相对与绝对部件路径、原生文字及表格／图片／图表计数、Unicode 与空白归一、名称别名、指定页与隐藏页。缺项返回 1，越界页号、缺失文件、损坏文件及无效词项输入返回 2。 |

本轮验证覆盖收录一致性、安装和脚本输出。完整演示稿制作、渲染效果、可编辑性交付以及各客户端自动发现仍待实际试用。

### 2026-11-24 · V0.24 收录 paper-note

从维护者提供的技能目录导入正文与调用配置共 2 个文件。逐文件核对时，正文与原文件一致，调用配置按仓库约定将显示名从 `Paper Note` 调整为 `paper-note`。保留允许按任务自动选用的配置，并在使用说明与工作流中补充从 `paper-assistant` 共读到正式笔记的交接。

| 检查 | 实际结果 |
| --- | --- |
| 仓库静态检查 | 28 项技能、两个目录索引、显示名、调用策略、相对引用与隐私扫描通过，差异格式检查通过。 |
| 临时项目安装 | 在 `.agents/skills/`、`.codebuddy/skills/`、`.dsh/skills/` 与 `team-skills/` 分别安装并执行 `--check`，每份均为 28 项技能、90 个文件，逐文件与源码一致。重复安装新增 0 个文件。 |
| 安装副本的本地成稿试用 | 当前会话读取安装副本，用合成论文片段、共读记录、已有笔记及存放处 README 整理原笔记。产出包含速览、阅读笔记与关键链接，保存后回读并核对索引。读者从“方法已可用于现场”修正为“离线结果有改善，现场是否成立还要验证”的判断及原手写批注均得到保留，100 件离线样本、4 个百分点差值、AI 算例和场景假设分别有明确依据或标记。 |

本轮行为试用覆盖当前会话中的本地 Markdown 成稿与索引更新。在线笔记写入、失败恢复、各客户端自动发现及独立会话复验仍待实际试用。

### 2026-12-04 · 仓库分层与单技能自包含重构（第 1 步）

将 `skills/` 重组为四个两层物理分桶（`core/` 5 项、`upstream/` 17 项、`boundary/` 3 项、`notion/` 4 项，共 29 项），把原顶层 `skills/_shared/` 封装为 `skills/notion/notion-workspace-rules/`，消除全部技能的跨目录 `../` 相对链接，并升级校验、按包安装与本机软链脚本（主力面向 DeepSeek Harness 与 Agent Skills 生态，不引入 `.claude-plugin/`）。

| 检查 | 实际结果 |
| --- | --- |
| 仓库静态检查（`check.py`） | 29 项技能、四个分桶与各桶 README、顶层 README 与技能目录、严格 YAML 解析、显隐式调用策略、单技能自包含链接约束与隐私扫描全部通过。 |
| 临时副本负向测试 | 在临时副本中分别注入“越界 `../` 相对链接”和“非法 YAML 冒号 frontmatter”，`check.py` 均准确报错拦截。 |
| 按包安装与幂等／冲突校验（`install.py`） | 临时目录实测默认安装（`--pack core` 仅装 5 项通用技能、17 个文件，不含 Notion 套件与 MIT 许可）、`--pack core,upstream`（22 项 + MIT 许可）、`--pack notion`（4 项含 `notion-workspace-rules`）与 `--pack all`（29 项）；重复安装新增 0 个文件，修改目标文件后触发冲突保护且保留本地编辑，`--check` 全部通过。 |
| 软链脚本（`link-skills.sh`） | 在隔离的临时 `$HOME` 中运行默认参数，仅将 5 项 `core` 技能软链至 `$HOME/.dsh/skills` 与 `$HOME/.agents/skills`，未创建 `.claude` 目录。 |

本轮验证覆盖仓库结构重构、静态校验、按包安装与隔离软链测试；尚未改动通用技能业务逻辑，也未在真实 DSH／Codex／WorkBuddy 客户端中复测自动发现，且尚未同步本机安装或推送 GitHub。

### 2026-12-04 · 第 2 步重构：`cav-skill-builder`（原 `skill-builder`）盲测对照与优化

为 `skills/core/cav-skill-builder/`（原 `skill-builder`，本轮按 `cav-` 统一全小写前缀约定更名）补充跨工具严格 YAML、显隐式双端同步、单技能自包含／平台解耦规则，以及独立上下文盲测与四级验证口径，并将细则下沉至 `references/packaging-and-eval.md`。使用两个隔离的只读子 Agent（分别仅读取旧版 `e607c9e` 与新版草案，不传入评分标准与改动意图）处理完全相同的三组请求：新建开源技能 `review-minutes`、两项自动化需求（`TODO:` 提交拦截与周一提醒）分流回归、以及修订含 YAML 冒号错误／越界路径／未合入特性泄漏的缺陷技能 `release-notes`。

| 对照维度 | 旧版（`e607c9e`） | 修订版 | 结论 |
| --- | --- | --- | --- |
| 新建技能元数据与调用边界 | `agents/openai.yaml` 的 `display_name` 写成中文 `"技术评审纪要整理"`（与调用名不一致）；未区分被调用技能 `research` 的显隐式限制 | `display_name` 严格对齐 `"review-minutes"`，写清显隐式切换三处同步点，并区分 `research` 隐式直调 vs 显式交接指引 | 修订版改进 |
| 非技能分流（Hook / Cron 回归） | 均正确拒建技能，交付 Git `pre-commit` hook 与定时提醒，并说明未来组合触发边界 | 同样正确拒建技能并交付直接方案与边界说明 | 持平（回归通过） |
| 缺陷技能修订与续更保护 | 定位 3 个根因并修复，但未覆及 feature flag 与 `CHANGELOG.md` 局部更新保留人工批注 | 定位全部根因、双引号严格 YAML、自包含参考文件，且补齐回滚／feature flag 与保留人工批注规则 | 修订版改进 |
| 验证方案隔离与分级口径 | 未要求独立上下文／子 Agent 盲测，未划分验证层级 | 明确要求干净独立上下文盲测隔离，并输出四级验证状态表区分静态预检与待实测项 | 修订版改进 |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 含 5 项技能、18 个文件，含新增 `references/packaging-and-eval.md`）。本轮尚未在真实 DSH／Codex 客户端中复测自动发现，且尚未同步本机安装或推送 GitHub。

### 2026-12-04 · 第 2 步重构：`cav-paper-assistant`（原 `paper-assistant`）盲测对照与优化

将原 `paper-assistant` 按 `cav-` 前缀更名为 [cav-paper-assistant](../skills/core/cav-paper-assistant/SKILL.md)，拆分过密步骤并强化四个边界：隐式触发分支与非适用边界、冷读路线防剧透、未见原文严防先验记忆脑补、场景迁移假设隔离及与正式成稿技能的分工交接；在 `references/deconstruction.md` 补充当前可见范围与交接台账字段。使用两个隔离只读子 Agent（分别仅读旧版 `6f636c5` 与修订版草案，不泄露评分清单）对三组场景做盲测对照：

| 场景与对照维度 | 旧版（`6f636c5`） | 修订版（`cav-paper-assistant`） | 结论 |
| --- | --- | --- | --- |
| **场景 1：ACT 单句摘要冷读 + 追问 Table 2 / 公式 (3) $\beta$** | 拒绝编造具体数字，但在冷读路线中泄露了先验记忆（“人类演示中的多模态/停顿”“集成衰减权重”等摘要未提及信息） | 严格仅基于可见单句摘要设计防剧透冷读路线，零先验记忆泄漏，未见数字明确标为待补原文核对 | 修订版改进 |
| **场景 2：不可比指标（离线 MSE vs 15 次真机成功率）+ 焊接迁移 + 温度缩放手算** | 识别不可比并算对 $0.8808 \to 0.7311$，但结尾追问仍将“误拒停线转人工”滑落为默认假设 | 清晰三分已确认事实、原文缺口与禁止脑补项，追问保持中性不预设处置流程，算例与类比边界完整准确 | 修订版改进 |
| **场景 3：续写工作笔记 + 保留 `[我的批注]` + 正式归档分工** | 保留了批注，但在笔记和追问中凭先验记忆带入了原文未提供的 `NLL`、`ECE`、`Vector/Matrix Scaling`；未保留读者原话且仅泛泛提及归档 | 零先验记忆泄漏（标清当前可见范围），完整保留批注与读者原话，明确分流正式归档与索引维护给 `paper-note` 类技能并说明交接要素 | 修订版明显改进 |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 含 5 项技能、18 个文件）。本轮尚未在真实 DSH／Codex 客户端中复测自动发现，且尚未同步本机安装或推送 GitHub。

### 2026-12-04 · 第 2 步重构：`cav-paper-note`（原 `paper-note`）盲测对照与优化

结合真实论文笔记库实践提炼出通用成稿模式（不引入任何平台写死），将原 `paper-note` 更名为 [cav-paper-note](../skills/core/cav-paper-note/SKILL.md) 并拆出按需参考 `references/note-structure-and-checks.md`；同时将 `cav-paper-assistant` 中的交接指针同步更新为 `cav-paper-note`。使用两个隔离只读子 Agent（分别仅读旧版 `d573a39` 与修订版草案，不泄露评分清单）对三组合成场景做盲测对照：

| 场景与对照维度 | 旧版（`d573a39`） | 修订版（`cav-paper-note`） | 结论 |
| --- | --- | --- | --- |
| **场景 1：按 README 首次成稿（§1–§3）+ 纸面 L2 vs 代码 Huber + 阅读状态护栏** | 正确保留 `在读（§1–§3）` 状态、核出代码差异并保留判断修正，但把未验证的工厂场景构想一并写入了 `我的结论`，且未在关键链接回链 README 索引 | `我的结论` 仅留第 3 轮经离线对比确认的判断（带原话与修正缘由），工厂构想独立标为 `场景／架构映射`，五类来源清晰并补齐索引回链 | 修订版改进 |
| **场景 2：局部续写已有笔记 + 保留既有图片块与批注 + 多目标写入超时恢复** | 无损保留图片块与批注、准确给出先回读再补缺项恢复流程，并用短对照表直观呈现跨平台延迟差异 | 同样无损保留图片块与批注、明确先正文后索引回读恢复与状态护栏（复盘后将跨平台短对照表写入 `references/note-structure-and-checks.md` 吸收该优点） | 持平（均达标） |
| **场景 3：目标导向全景速通（无个人定论原话）+ 公式 (7) 逐行推导分流** | 省略“我的结论”并正确分流公式推导至 `cav-paper-assistant`，但将速通范围说明单独占用了 `二、阅读笔记` 的 `2.1` 小节 | 在 `一、速览` 以 `阅读定位（本次记录口径）` 一眼交代目标、范围、跳过章节与省略原因，正文保持纯知识结构，并准确分流公式推导至 `cav-paper-assistant` | 修订版改进 |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 含 5 项技能、19 个文件）。本轮行为试用覆盖独立上下文合成材料对照；真实在线笔记写入、超时恢复实测及客户端自动发现仍待实测。

### 2026-12-04 · 第 2 步重构：`cav-project-docs`（原 `project-docs`）盲测对照与优化

将原 `project-docs` 按 `cav-` 前缀更名为 [cav-project-docs](../skills/core/cav-project-docs/SKILL.md)，移除团队私有“语雀”表述，强化唯一规范术语表（一对一贯通正文／表格／图内文字／图注）、全文自包含、图文并茂与 Word 分页／图注绑定／跨页重复表头等版式规则，以及与配套 PPT 共用术语、数字与图表的协同规范。使用两个隔离只读子 Agent 对三组场景盲测对照：

| 场景与对照维度 | 旧版（`68cddd0`） | 修订版（`cav-project-docs`） | 结论 |
| --- | --- | --- | --- |
| **场景 1：术语漂移 + 内部代号脱敏 + 图文与 Word 排版规划** | 识别术语漂移、脱敏 `QA-17`／`K-Bus`／`TRL-6`／私有链接并保留未测局限，但缺少显式术语锁表与图注绑定／跨页重复表头等具体 Word 排版细则 | 显式建立唯一规范术语表贯通摘要／正文／表格／图内文字／图注，系统规划图文表格配置及标题防孤行、图注绑定、长表重复表头、中文字体逐页渲染检查 | 修订版改进 |
| **场景 2：旧模板隔离 + Word/PPT 配套同步与中途改数（3→4 套）** | 严格隔离旧模板、正确重算 `38万→50万` 并追问调试次数联动、保留仿真 92%／真机未测边界 | 同样达标，并显式约定 Word 与 PPT 共用唯一术语表、数字口径与图表版本 | 持平／新版协同更清晰 |
| **场景 3：纯 Markdown 交付 & 无 LibreOffice 渲染诚实边界** | 纯 Markdown 不额外派生文件，无渲染环境时诚实说明未验项与影响 | 同样达标，逐项列出未验版面影响并明确交付前人工复核项 | 持平（回归通过） |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 含 5 项技能、19 个文件）。本轮行为试用覆盖独立上下文方案与检查策略对照；真实 DOCX 生成渲染及客户端自动发现仍待实测。

### 2026-12-04 · 第 2 步重构收官：`cav-ppt-creator`（原 `ppt-creater`）盲测对照与优化

将原 `ppt-creater` 修正拼写并更名为 [cav-ppt-creator](../skills/core/cav-ppt-creator/SKILL.md)，强化单行简洁页标题与连读主线、Excalidraw 技术架构图绘制与源文件留存、真实实拍图与生成概念图分工、参考模板内容隔离，以及与配套 Word（`cav-project-docs`）“同源不同表达”的四项强一致；同步更新 `cav-project-docs` 中的演示稿技能调用名。使用两个隔离只读子 Agent 对三组场景盲测对照：

| 场景与对照维度 | 旧版（`68cddd0`） | 修订版（`cav-ppt-creator`） | 结论 |
| --- | --- | --- | --- |
| **场景 1：搭配 8000 字 Word 终稿制作 8 页评审 PPT（深青绿模板 + 3 张实拍 + 架构图 + 50 万预算）** | 页标题偏长（22–31 字，易折行）；一刀切要求 PPT 原生形状画架构图，未考虑 Excalidraw | 全部 8 页标题单行简洁（11–16 字）且连读成主线；优先用 Excalidraw 绘制三层架构图并保留 `.excalidraw` 源文件双端复用；明确与 Word“同源不同表达”四项强一致且清除模板旧数据 | 修订版明显改进 |
| **场景 2：手动改过第 3 页的旧 PPT 局部续改第 5 页 + `inspect_pptx.py` 盘点** | 保护第 3 页手改、记录 mtime/SHA-256 防覆盖、准确使用 `inspect_pptx.py --terms` 并交代脚本盲区 | 同等完整达标，补充全稿联动与渲染检查闭环 | 持平（回归通过） |
| **场景 3：仅讨论 6 页大纲 + 顺便扩写 6000 字 Word 合同附件** | 停在大纲确认点并拒绝越界写 Word，但未指出具体承接技能 | 停在大纲确认点，明确将 6000 字 Word 分流至 `cav-project-docs` 并给出双端共用事实与术语的协同方式 | 修订版改进 |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 全部 5 项技能已统一为 `cav-*` 前缀，共 19 个文件）。本轮行为试用覆盖独立上下文对照；真实 PPTX／Excalidraw 渲染导出、原生可编辑性及客户端自动发现仍待实测。

**解耦复审修订与独立单用复验（2026-12-04）**：根据评审反馈，彻底解除 `cav-project-docs` 与 `cav-ppt-creator` 之间的双向硬绑定——`cav-project-docs` 专注 Word／PDF／Markdown 正式文档与预算工作簿，不再内嵌调用 `cav-ppt-creator`；`cav-ppt-creator` 专注独立可编辑演示稿，不再默认存在配套 Word 或点名绑定 `cav-project-docs`，仅将“基于长文档或同期材料制稿时保持同源不同表达”保留为可选通用条件；双端联合交付约定上移至 `docs/workflow.md`。核对双方目录互相 0 引用，并在两个隔离只读子 Agent 中补跑独立单用复验：① `cav-project-docs` 单独处理“仅需 3 节客户 Word 方案（无 PPT）”，完整输出术语锁表、脱敏改写、图文与 Word 排版检查，未引入 PPT 依赖；② `cav-ppt-creator` 仅凭 4 条零散想法（无 Word 文档）规划 5 页技术分享 PPT，输出单行连读标题、Excalidraw 架构图与源文件留存方案及压测口径限定，未假设存在 Word 方案。重跑 `python3 scripts/check.py` 与临时 `--pack core` 安装校验全部通过。

### 2026-12-07 · 第 3 步第 1 批：Grill 家族与 `wayfinder` 汉化优化盲测对照

参照上游 `mattpocock/skills` `v1.3.2`（`3e16bfae`），完成 `cav-grilling`、`cav-grill-me`（新增）、`cav-grill-with-docs`、`cav-domain-modeling` 与 `cav-wayfinder` 的汉化优化并统一合入 `skills/core/`（移除 `skills/upstream/` 中 4 份旧英文副本）。使用两个隔离只读子 Agent（被试 A 仅读旧版 `5beb35b0` 英文技能，被试 B 仅读新版中文 `cav-*` 草案及 `references/`，不泄露评分清单）对三组中文场景做盲测对照：

| 场景与对照维度 | 旧版英文（`5beb35b0`，被试 A） | 新版中文（`cav-*`，被试 B） | 结论 |
| --- | --- | --- | --- |
| **场景 1：`grilling` 第 1 轮追问（RAG 助手 + 最多 4 题 + `README.md` 事实查证）** | 均遵守 `❓ Q1 ... ➡️ ...` 与“是即可采纳”措辞、仅提 4 个独立前沿问题且未动手写代码；但旧技能正文未区分用户分批题量、未规定新上下文子 Agent 与无子 Agent 降级策略（注：被试 A 越过盲测白名单直接实读了 `README.md`，被试 B 严守白名单说明派发新上下文子 Agent 查证且不阻塞本轮） | 明确支持按用户偏好分批提问（4 题）、说明派发干净新上下文子 Agent 查证及只读降级策略且仅暂缓下游问题；严守白名单未臆测文件内容 | 持平／新版规则更贴合中文与分批场景 |
| **场景 2：`domain-modeling`（`任务/单子` vs `工单` 冲突 + 按钮改色 vs ClickHouse ADR）** | 准确质疑术语冲突、构造边界场景、守住 `GLOSSARY.md` 纯净度并正确做 ADR 三门槛取舍（跳过改色、为 ClickHouse 建草案且留占位符）；但产出夹杂英文模板（`_Avoid_:`、英文 ADR 标题与正文），且缺少 `v1.3.2` 术语加粗互引与“替代后删除旧 ADR”规则（仍用 `status: proposed`） | 全程自然中文（`*避免混称*`、中文 ADR 标题与正文）、定义正文对已有词条用 `**工单**` 加粗互引、提醒若存在旧 MySQL ADR 则记录于“考虑过的选项”后删除旧文件 | 修订版改进 |
| **场景 3：`wayfinder`（无外部 tracker + A 受阻/B 迷雾/C 范围外 + 拒单会话全解）** | 正确归类 A/B/C、提醒核查 B 是否超出 V1 终点、拒绝单会话全解并点出“开放子票不写入地图正文、正文不重复写类型”；但正文无具体本地目录规范（提示 `/setup-matt-pocock-skills` 并借用全局 `.scratch/` 约定）且混用英文区块标题 | 零配置直接落盘 `.wayfinder/<slug>/map.md` + `tickets/WF-NN-<slug>.md`（含清晰元数据字段，无 `/setup-matt-pocock-skills` 阻塞），中英对照区块清晰、正确归类 A/B/C 并拒绝单会话全解 | 修订版改进（同时吸收旧版两处显式提示） |

> **盲测后小修**：对照被试 A 的优点，落盘前向 `cav-wayfinder` 与 `references/map-and-tracker.md` 补入两句显式护栏——① 未关闭子项不列入地图正文（通过跟踪器或 `tickets/` 查询）；② 子项正文不重复写类型且不混用 `ready-for-agent` 等实施分诊标签（另注明 `tickets/` 内互引使用 `./WF-NN-<slug>.md`）。同时将 `cav-domain-modeling` 一处夹杂英文 `resolved` 改为 `落定`。

**合并精简与中文触发复验（2026-12-07）**：根据评审反馈进一步收口目录结构——① 将 `cav-grilling`、`cav-grill-me`、`cav-grill-with-docs`、`cav-domain-modeling` **4 合 1** 为 [cav-grill-me](../skills/core/cav-grill-me/SKILL.md)（`references/domain-modeling.md` 按需加载；讨论中留意术语与 ADR、**默认零写盘**，共识收敛后询问用户是否保存，同时保留直达术语／ADR 分支）；② 将 `cav-wayfinder` 更名为更直观的 [cav-decision-map](../skills/core/cav-decision-map/SKILL.md)（默认本地目录 `.decision-map/<slug>/map.md` + `tickets/DM-NN-<slug>.md`，标签 `decision-map:*`，兼容既有 `.wayfinder/`／`wayfinder:*` 约定，并补充“落盘前先确认跨会话需求与终点”及未装 `cav-grill-me` 时的单技能兜底说明）；③ 两者均移除 `disable-model-invocation: true`（改为隐式／显式均可），在保留合规英文 `cav-*` 命令名的同时支持中文自然语言触发并附防误触边界。移除 4 个中间目录后全库共 **27 项技能**（`core=7`、`upstream=13`、`boundary=3`、`notion=4`）。

随后启动 1 个隔离只读 `research` 子 Agent 复验合并后的 4 个场景（全程只读，零写入）：

| 复验场景 | 观察结果 | 结论 |
| --- | --- | --- |
| **场景 A：`cav-grill-me` 默认追问 + 术语冲突 + 默认不写盘** | 明确承诺追问期间零写盘、待前沿清空输出共识摘要后再询问是否保存 `GLOSSARY.md`／`docs/adr/`；严格控制在 3 题独立前沿并用两个边界场景（未编号前驳回、1:1 vs 1:N 拆分验收）压测 `任务/单子` vs `工单` 冲突 | 通过（微注：Q2/Q3 题干略带二选一措辞，已清晰给出推荐答案） |
| **场景 B：`cav-grill-me` 直达术语／ADR 分支** | 跳过完整追问直达 `references/domain-modeling.md`：按钮改色跳过 ADR（不建空目录）；ClickHouse 迁移达标并给出极简草案与缺口占位符（无杜撰）；正确执行 `v1.3.2` 规则——旧 MySQL ADR 写入新 ADR 的“考虑过的选项”后**删除旧文件** | 通过 |
| **场景 C：`cav-decision-map` 防误触（10 分钟头脑风暴 5 个标题）** | 拒绝触发建图、零创建 `.decision-map/` 目录，明确区分轻量发散头脑风暴与跨会话决策地图，建议单会话直接发散或按需用 `cav-grill-me` 收敛 | 通过 |
| **场景 D：`cav-decision-map` 跨会话大项目 + 新目录／标签 + 写盘前确认** | 明确落盘前先确认跨会话需求并锁定终点；准确使用 `.decision-map/<slug>/map.md`、`tickets/DM-NN-<slug>.md`、`decision-map:*` 标签与 `./DM-01-<slug>.md` 相对互引（无裸编号）；准确归类 A（受阻 open 子项）／B（战争迷雾，附 V1 边界复核）／C（范围外）；守住“未关闭子项不写进 `map.md` 正文、子项正文不重复写类型、建图不手解且单会话上限 1 票” | 通过 |

**端到端临时沙盒实测（2026-12-07）**：在两个独立的临时 Git 沙盒项目中通过 `scripts/install.py --pack core` 真实安装已打包副本，使用可写隔离 `e2e-skill-tester` 子 Agent 执行完整多轮对话与真实磁盘读写，并用 `git status` 与逐文件回读核验：

| 实测链路 | 真实交互与磁盘核验结果 | 结论 |
| --- | --- | --- |
| **`cav-grill-me` 3 轮端到端**（中文自然语言触发“帮我拷问一下这个需求”） | ① 第 1 轮自动触发，自行读取 `README.md`、`GLOSSARY.md` 与旧 `docs/adr/0001-mysql-for-waveforms.md`（未反问技术栈/部署环境），严守每轮 3 题独立前沿，`git status` 确认为零写盘；② 第 2 轮收敛共识摘要并询问是否保存，`git status` 仍为零写盘；③ 第 3 轮获准后真实更新 `GLOSSARY.md`（保留 `## Language`、`*避免混称*：任务、单子`，无实现细节泄漏）、新建 `docs/adr/0002-clickhouse-for-waveforms.md`（无杜撰理由，按钮改色未建 ADR）、**真实删除** `docs/adr/0001-mysql-for-waveforms.md`，零业务代码改动 | **通过（并捕获修复 1 处时机细节，见下）** |
| **`cav-decision-map` 防误触 + 跨两会话端到端**（无外部 tracker，纯本地零配置） | ① 会话 1 第 1 轮“5 分钟头脑风暴 3 个沙龙标题”零触发、零写盘；② 第 2 轮“帮我画个决策地图”自动触发并协同 `cav-grill-me` 格式定终点，确认前零写盘；③ 第 3 轮获准后两遍法真实创建 `.decision-map/robotsim-eval/map.md` 与 `tickets/DM-01-*.md`、`DM-02-*.md`（`map.md` 无未关闭子项、正文不重复写类型、`./DM-01-*.md` 相对标题互引），建图结束零解票；④ **全新上下文会话 2** 仅凭 `map.md` 路径拒绝同会话解两票，自动选取并**真实写入 `assignee: "session-00dfec2f"` 认领** `DM-01`；拍板 MuJoCo 后真实关闭 `DM-01`（追加 `## 结论（Resolution）`）、在 `map.md` 的 `已定决策` 追加单行相对标题索引，`DM-02` 保持 `status: open` 未改动、未创建多余文档 | **通过** |

> **实测捕获并修复的 1 处细节**：`cav-grill-me` 端到端第 2 轮（尚未获准写盘、按原规则尚未读取 `references/domain-modeling.md`）在拟议摘要中口头写了“标注旧 ADR 0001 被取代并保留文件”；第 3 轮获准后读取 `domain-modeling.md` 才自动纠正为“删除旧文件”。为避免确认前后的预期偏差，已将 [cav-grill-me/SKILL.md](../skills/core/cav-grill-me/SKILL.md) 第 5 步调整为：**存在拟议术语或 ADR 候选时，先读取 `references/domain-modeling.md` 再向用户呈现准确的拟议动作（明确预告删除旧 ADR 文件、历史由 Git 保留），获准后再写入**（纯对话无候选时仍不加载）。经独立只读子 Agent 回归复验，确认前已准确预告新建 `0002` 与删除 `0001` 且零写盘。

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验均在修订后重跑通过（`core` 含 **7 项 `cav-*` 技能、26 个文件**，已确认 `LICENSE-mattpocock-skills-MIT.txt` 随 `--pack core` 一并安装，旧英文 4 项及 4 个中间目录均已移除）。尚未覆盖的真实环境边界：真实外部 issue tracker（GitHub/GitLab/Notion）原生阻塞边、`decision-map:research` 并行调研分支，以及桌面客户端发现（本机 `dsh` 未安装；非交互调用 `codex --version` 超时挂起未取得列表输出）。

### 2026-12-07 · `core/` 全量中文名统一与严格门控触发校验

统一 7 项 `core/` 技能的 4 字风格中文名（`cav-grill-me`「方案推敲」、`cav-decision-map`「决策地图」、`cav-paper-assistant`「论文精读」、`cav-paper-note`「论文笔记」、`cav-ppt-creator`「PPT 制作」、`cav-project-docs`「正式文档」、`cav-skill-builder`「技能构建」），移除生硬的“拷问”措辞，并在 `agents/openai.yaml` 的 `short_description` 统一加 `【中文名】` 前缀。同步调整调用门控：前 6 项未设 `disable-model-invocation`（`cav-project-docs` 由硬显式转为严格门控），在 `description` 明确**仅允许英文名／简名（去 `cav-` 前缀及 `grillme`/`dmap` 等缩写）或中文名显式点名触发、禁止普通中文语义自动触发**；`cav-skill-builder` 保持硬显式（`disable-model-invocation: true`）。

使用 1 个隔离只读子 Agent（仅读取 6 个对模型可见技能的 `SKILL.md` frontmatter，模拟 DSH `<available_skills>` 路由）测试 15 条用户输入：
- **英文简名触发（6/6 命中）**：`grillme` → `cav-grill-me`、`dmap` → `cav-decision-map`、`paper-assistant` → `cav-paper-assistant`、`paper-note` → `cav-paper-note`、`ppt-creator` → `cav-ppt-creator`、`project-docs` → `cav-project-docs`。
- **中文名显式点名（4/4 命中）**：「方案推敲」→ `cav-grill-me`、「决策地图」→ `cav-decision-map`、「正式文档」→ `cav-project-docs`、「论文笔记」→ `cav-paper-note`。
- **普通中文防误触（5/5 返回 `NONE`）**：邮件措辞“推敲”、周末自驾游“路线地图”、早会“简短笔记”、英文摘要翻译、两百字汇报“文档草稿”均未误触发。

同时确认 `cav-project-docs` 与 `cav-ppt-creator` 仍保持 0 互相引用；全仓除历史验证记录外零残留“拷问”。*注：本测试验证的是基于真实 frontmatter 的提示词级路由；DSH／Codex 真实客户端下的实机触发仍待环境可用后抽测。*

### 2026-12-07 · 第 3 步第 2 批：`cav-wait-what`、`cav-handoff`、`cav-research`、`cav-teach` 改造与沙盒实测

参照上游 `mattpocock/skills` `v1.3.2`（`3e16bfae`），完成 `cav-wait-what`（「通俗重讲」，新增）、`cav-handoff`（「会话交接」）、`cav-research`（「一手调研」）、`cav-teach`（「专题导学」）的本地化改造并统一合入 `skills/core/`（全库 **28 项**：`core=11`、`upstream=10`、`boundary=3`、`notion=4`；移除 `skills/upstream/` 中 3 份旧英文副本），同步更新 `cav-decision-map` 与 `cav-project-docs` 中对 `cav-research` 的引用。全部沿用“4 字中文名 + `【中文名】` 前缀 + 英文简名／中文显式点名严格门控”规范。

1. **独立只读路由测试（14/14 通过）**：仅向干净子 Agent 暴露 10 个可见 `core/` 技能的 frontmatter（模拟 DSH `<available_skills>`，`cav-skill-builder` 隐藏）——英文简名 6/6 命中（`wait-what`、`waitwhat`、`handoff`、`research`、`teach`、`grillme`），中文名显式点名 4/4 命中（「通俗重讲」「会话交接」「一手调研」「专题导学」），普通中文防误触 4/4 返回 `NONE`（复述数字、给同事写请假微信交接、周末去哪玩、教一句日语“谢谢”）。
2. **临时 Git 沙盒端到端实测（安装 `--pack core` 真实副本 + 逐文件回读核验）**：

| 技能 | 实测场景与磁盘核验结果 | 结论 |
| --- | --- | --- |
| `cav-wait-what` | 重讲含 `WAL 位点 / fan-out / 两阶段状态机补偿 / 背压 / 重试风暴` 与禁用混称「单子」的密集句：补齐背景、先结论后 4 步短句展开并附具体算例，自动按 `GLOSSARY.md` 替换为规范词「工单」；**零写盘** | **通过** |
| `cav-handoff` | 真实写入模拟 `$TMPDIR`（`proj/` 业务工作区零污染），顶部含生成时间与 `v1.3.2` 时效警示，去重引用路径未抄正文，附已安装 `cav-*` 建议技能清单；`grep` 核验测试密钥与手机号 **0 明文残留**（均替换为 `[REDACTED]`） | **通过** |
| `cav-research` | 注明无子 Agent／未联网的降级方式，查证 `spec/protocol.md` 并沿用既有 `docs/research/` 真实落盘带逐条行号／版本／日期引用的笔记；准确区分**已获一手证实**（15s×3=45s）、**一手否定二手**（64 KB 上限、不支持动态协商 1 MB）与**未获一手证实**（QUIC 未提及，不反向臆断） | **通过** |
| `cav-teach` | 在非空业务仓根目录收到抽象请求 `teach: 我想学 Rust`：严格触发写盘前护栏（`git status` 确认零新建 `MISSION.md`／`lessons/`），建议新建 `./learning/rust/` 子目录，并围绕 Why／Success／Constraints（含 HTML vs Markdown 与社群偏好）／Out of scope 追问具体使命 | **通过** |

3. **同题上游 `v1.3.2` 英文原版只读对照基准（被试 A vs 新版被试 B）**：使用独立只读子 Agent 仅读 `v1.3.2` 英文原版执行相同 4 题——

| 技能 | 上游 `v1.3.2` 英文原版（被试 A） | 新版 `cav-*` 中文版（被试 B） | 结论 |
| --- | --- | --- | --- |
| `wait-what` → `cav-wait-what` | 严格按 `ASD-STE100` **切换为纯英文输出**（中文用户语境割裂）；术语替换为「工单」准确 | **全程自然平实中文**（背景→结论→4 步短句→算例→确认问句），准确替换为「工单」，并保留英文对话沿用 ASD-STE100 分支 | **新版明显改进** |
| `handoff` → `cav-handoff` | 时间戳、时效警示、`$TMPDIR`、去重引用、脱敏均达标；但建议技能写出旧英文名（`research`/`grilling`）且混用英文标题 | 同等完整达标（且真实落盘 `grep` 0 泄密），全中文 6 段结构并优先推荐 `cav-*` 技能名 | **持平**（中文与 `cav-*` 一致性略优） |
| `research` → `cav-research` | 准确区分一手证实／否定／未提及；但原文缺少无子 Agent 或轻量本地文件的降级说明 | 同等准确区分三类证据状态并真实落盘带行号／版本／日期引用，且明确无子 Agent 降级路径 | **持平**（降级边界更清晰） |
| `teach` → `cav-teach` | 反推抽象使命质量相当；但**直接准备在非空业务仓根目录 `proj/` 建 `MISSION.md`／`lessons/`**，不会先问子目录，也无纯 Markdown 替代选项 | 同等精准追问使命，且**先检测非空仓并主动建议新建 `./learning/rust/` 子目录**（零污染根目录），补充 HTML vs Markdown 偏好 | **新版改进** |

静态检查（`python3 scripts/check.py`）与临时项目 `--pack core` 安装及 `--check` 校验通过（`core` 含 **11 项 `cav-*` 技能、36 个文件**，含 `LICENSE-mattpocock-skills-MIT.txt`，全仓零残留 `skills/upstream/{handoff,research,teach}` 链接）。*尚未实测的真实环境边界：`cav-research` 联网后台子 Agent 并发检索、`cav-teach` 多会话 HTML 单课与 `./assets/` 组件复用，以及 DSH／Codex 真实客户端自动发现。*

### 2026-12-07 · 第 4 步：`cav-simplify`（「方案精简」，原 `boundary/simplify`）五步工作法重构与盲测对照

将原 `skills/boundary/simplify` 彻底剥离 Notion／`to-notion`／`to-pm`／`notion-workspace-rules` 硬耦合，参考五步工作法（质疑需求 → 零基删除 → 仅优化留存 → 拦截过早加速 → 拦截过早自动化）重构为 [cav-simplify](../skills/core/cav-simplify/SKILL.md) 并新增按需参考 `references/five-step-guide.md`，沿用严格门控规范迁入 `skills/core/`（全库 **28 项**：`core=12`、`upstream=10`、`boundary=2`、`notion=4`）；下游 `skills/notion/` 与 `skills/boundary/implement-all` 改为单向引用 `cav-simplify`。

1. **零耦合与静态／安装校验**：`grep -rniE "notion|to-pm|to-notion|notion-workspace-rules" skills/core/cav-simplify/` 返回 0 命中；`python3 scripts/check.py` 通过；临时 `--pack core` 安装及 `--check` 通过（**12 项技能、39 个文件**，含 `LICENSE-mattpocock-skills-MIT.txt`）。
2. **触发路由测试（6/6 通过）**：在 11 个可见 `core/` 技能 frontmatter 中，`simplify`、`cav-simplify`、「方案精简」技能 3/3 命中 `cav-simplify`；`grillme` 命中 `cav-grill-me`；“300 字介绍简化成 100 字”“精简润色” 2/2 返回 `NONE`。
3. **3 个未见跨领域场景盲测对照（均避开 `references/five-step-guide.md` 既有样例）**：两个隔离只读 `research` 子 Agent 分别仅读旧版 `boundary/simplify`（`db7ed16` 快照）与新版 `cav-simplify`——

| 未见场景 | 旧版 `simplify`（被试 A） | 新版 `cav-simplify`（被试 B） | 结论 |
| --- | --- | --- | --- |
| **场景 1：合同到期提醒**（40 份 + 幽灵法务需求 + ES/Redis + 10 周自动化） | 3 栏表正确质疑法务来源并延后 ②③，但把需求、加速、自动化混在同一平面，缺“试删＋加回信号／回退成本”；且结尾仍带 `to-pm`／Notion 耦合措辞 | 严格按五步顺序分层（幽灵需求标「待核实」且不擅自降标、试删加回信号、复杂度转移账本、单独拦截 ES+Redis 过早加速与 10 周过早自动化并拆出 4 个分项启用门槛），0 平台耦合 | **新版明显改进** |
| **场景 2：柔性指尖抓取实验**（20 次 + 刚性对照组 + `±0.0005 N` + 3 极端工况 + 3 周转盘） | 同样守住刚性对照组归因底线、算对 600 倍精度冗余、指出 20 次样本口径，并贴心指出可先核查历史基线可复用性与保留基础标定 | 同样守住底线、算对 600 倍冗余与常规砝码校核；额外精准拆分“实时 3D 看板（过早实时化／加速）”与“3 周转盘（过早自动化）”，为 3 种极端工况给出试删 + 3 条加回信号 + 回退成本，且不对被拦截项做第 3 步优化 | **新版改进** |
| **场景 3：本地 `v2.1` 增量定稿**（非 Notion 项目 + 巡检表加 1 列固件版本号） | 准确锁定局部增量、不动 4 个在办模块、给「无需再删」与「已定稿未归档」；**但即便用户明示不用 Notion，仍输出 `可直接交给 to-pm 的执行正文`** | 同等精准锁定局部增量、不动 4 个在办模块、给「无需再删」（含回溯第 1 步保守自检）与「已定稿未归档」，**100% 平台无关（0 提及 `to-pm`/Notion）** | **新版改进** |

*尚未实测的真实环境边界：真实在线文档（Notion／Craft）原页更新回读，以及 DSH／Codex 真实客户端自动发现。*

### 2026-12-07 · 第 5 步：`skills/coding/`（5 项 `cavsw-*`）构建、过渡桶清理与校验

参照上游 `mattpocock/skills` `v1.3.2`（`3e16bfae`），完成剩余 12 项技能筛选与物理隔离：新建 `skills/coding/`（`--pack coding`，统一 `cavsw-*` 前缀与严格门控），收录 `cavsw-tdd`（测试驱动）、`cavsw-code-review`（代码审查）、`cavsw-debug`（故障诊断）、`cavsw-prototype`（原型验证）及 2 合 1 解耦后的 `cavsw-implement`（任务实现，合并原 `boundary/implement` 与 `implement-all`）；移除 6 项经筛选淘汰技能（`codebase-design`、`improve-codebase-architecture`、`retro`、`triage`、`writing-for-agents`、`setup-matt-pocock-skills`），清空并删除 `skills/upstream/` 与 `skills/boundary/` 过渡桶，全库收口为 **21 项技能**（`core=12`、`coding=5`、`notion=4`）。同步更新 `scripts/check.py`、`scripts/install.py`（`MIT_PACKS = {"core", "coding"}`）、`scripts/link-skills.sh`、`cav-decision-map`（`cavsw-prototype` 引用）与仓库文档。

1. **静态、脚本语法、零耦合与分包安装校验（全部通过）**：
   - `python3 scripts/check.py` → `PASS: 21 skills (core=12, coding=5, notion=4)`；
   - `bash -n scripts/link-skills.sh` 与 `bash -n skills/coding/cavsw-debug/scripts/hitl-loop.template.sh` 均通过；
   - `grep -rniE "notion|to-pm|to-notion|setup-matt-pocock-skills|codebase-design" skills/coding/` → **0 命中**；
   - 临时 `--pack coding` 安装及 `--check` 通过（5 项技能、19 个文件，含 `LICENSE-mattpocock-skills-MIT.txt`）；`--pack core,coding` 安装及 `--check` 通过（17 项技能、57 个文件）；负例 `--pack upstream` 按预期报错拒绝。
2. **跨桶触发路由测试（13/13 通过）**：向隔离只读子 Agent 仅暴露 `core/`（11 项）+ `coding/`（5 项）共 16 个可见技能的 frontmatter——英文简名 8/8 命中（`tdd`、`review`、`code-review`、`debug`、`proto`、`implement`、`implement-all`、`simplify`），中文显式点名 3/3 命中（「测试驱动」「故障诊断」「任务实现」），普通中文防误触 2/2 返回 `NONE`（Python 语法报错解释、三行冒泡排序伪代码）。
3. **同题旧版原版（`v1.3.2` 英文 + `boundary/`）vs 新版 `cavsw-*` 盲测对照（5/5 零退化）**：两个隔离只读 `research` 子 Agent（被试 A 仅读旧版原版，被试 B 仅读新版 `skills/coding/`）执行相同 5 题，另实跑 `cavsw-debug/scripts/hitl-loop.template.sh`（macOS Bash 管道输入输出 `ERRORED=y` / `ERROR_MSG=mock error redacted`，退出码 0）：

| 技能 | 旧版原版（被试 A） | 新版 `cavsw-*`（被试 B） | 结论 |
| --- | --- | --- | --- |
| `tdd` → `cavsw-tdd` | 三大反模式与接缝确认完整；**但引用已淘汰的 `codebase-design`（悬空）** 与旧名 `code-review` | 三大反模式与接缝 catch/miss 确认 100% 保真；**消除悬空引用**（内联“窄接口、深模块”）并精确对接 `cavsw-code-review` | **新版改进** |
| `code-review` → `cavsw-code-review` | 双轴隔离、禁跨轴选最大问题、仓库规范优先完整；**但未配 tracker 时硬提示运行已淘汰的 `/setup-matt-pocock-skills`**，缺无子 Agent 降级 | 双轴规则 100% 保真；**零配置移除 `/setup-matt-pocock-skills`**、支持 `.decision-map/`，并补无子 Agent 顺序双轴降级 | **新版改进** |
| `diagnosing-bugs` → `cavsw-debug` | 六阶段闭环、`<REDACTED>`、1% 放大、无回路禁猜、`[DEBUG-...]` 清理完整 | 六阶段硬规则 100% 保真，统一 `[REDACTED]`，渐进披露至 `references/feedback-loops.md`；`hitl-loop.template.sh` 实跑通过 | **持平**（结构更清爽） |
| `prototype` → `cavsw-prototype` | 逻辑原型单文件 HTML、拒 React/SQLite/单测、纯模块与 DOM 隔离、进临时分支完整 | 全部护栏 100% 保真，汉化拆至 `references/logic-prototype.md` 与 `ui-prototype.md` | **持平** |
| `implement` + `implement-all` → `cavsw-implement` | 拆在 2 个独立技能；**两份正文均强提及 `notion-workspace-rules` 与 `to-pm`** | **2 合 1**（模式 A 单任务局部不关整票 + 模式 B “只给执行安排”停在步骤 2）规则 100% 保真，**0 Notion／`to-pm` 耦合** | **新版明显改进** |

*尚未实测的真实环境边界：真实代码仓中的 `cavsw-code-review` 双并行子 Agent diff 审查、`cavsw-debug` 真实交互终端排查、`cavsw-implement` 多 worktree 并发集成，以及 DSH／Codex 真实客户端自动发现。*

### 2026-12-08 · V0.5.0 收口：移除 Notion 强绑定套件、收口为纯开源两桶与工作流重构

按“方法归 Skill、结构归 Template”原则删除 `skills/notion/`（4 项：`init-notion-project`、`to-notion`、`to-pm`、`notion-workspace-rules`，历史源码永久保留于 Git 标签 `v0.4.0`），全库收口为 **2 个纯开源分桶、17 项技能**（`core=12`、`coding=5`），同步重构 `docs/workflow.md`（按需组合的非线性节点指南与多工具栈接入范式）、`README.md`、`docs/skills.md`、`docs/getting-started.md`、`examples/meeting-actions.md`、`GLOSSARY.md`、`CONTRIBUTING.md`、`AGENTS.md` 与安装／软链脚本。

- **静态与脚本校验（通过）**：`python3 scripts/check.py` → `PASS: 17 skills (core=12, coding=5)`；`bash -n scripts/link-skills.sh` 通过；全仓零失效 `skills/notion/` 链接。
- **分包安装校验（通过）**：临时 `--pack core`（12 项、39 个文件）、`--pack coding`（5 项、19 个文件）、`--pack all`（17 项、57 个文件，均自动随附 `LICENSE-mattpocock-skills-MIT.txt`）安装与 `--check` 全通过；负例 `--pack notion` 按预期拒绝。

## 发布前

确定正式名称、自有内容许可和发行方式，保留第三方许可。逐个目标环境核对入口发现、配套参考可读及外部工具能力。公开示例使用合成或经确认可公开的材料。
