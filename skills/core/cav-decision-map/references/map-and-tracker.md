# 地图模板与跟踪器约定

在创建决策地图、决策子项，或使用默认本地 Markdown 目录落盘时查阅。

## 地图正文模板

> **未关闭（open）的决策子项不列入地图正文**，统一通过跟踪器的子项查询或本地 `tickets/` 目录获取。

```markdown
## 终点（Destination）

<抵达本次地图终点时应看到什么：一份规格、一项锁定决策或某次改造。1–2 句话，每次会话先对照它。>

## 全局备注（Notes）

<所属领域；每次会话需参考的技能；本轮长期偏好或硬约束>

## 已定决策（Decisions so far）

<!-- 仅作索引：每个已关闭决策子项占一行，足以判断相关性，详情点链接看子项 -->

- [<已关闭决策标题>](<真实链接或相对路径>)：<一句话结论摘要>

## 未细化（Not yet specified / 战争迷雾）

<!-- 属于终点范围内、但当前还无法精确陈述成 ticket 的模糊区域；随前沿推进逐步升级 -->

## 范围外（Out of scope）

<!-- 明确划出本次终点的事项；若已有子项须关闭并附链接，不进“已定决策”，永不升级 -->
```

## 决策子项模板

每个子项体量控制在**单次会话**可收敛的范围内；正文只写问题（**不重复写类型**，也不写答案），结论在解决后以评论或结论区记录：

```markdown
## 问题（Question）

<本子项要解决的具体决策或调研问题>
```

- 标签仅取四选一：`decision-map:grilling`、`decision-map:research`、`decision-map:prototype`、`decision-map:task`（不混用 `ready-for-agent` 等实施分诊标签；若既有项目已沿用 `wayfinder:*` 标签则保持一致）。
- **前沿（frontier）定义**：状态为未关闭（open）+ 所有阻塞它的前置子项均已关闭 + 尚未被认领（unassigned）。

## 跟踪器落盘优先级

1. **项目已有约定优先**：若目标项目已配置 GitHub Issues、GitLab Issues、Notion 或其他跟踪器，优先使用其原生父子关系、标签、指派（认领）与原生阻塞依赖关系（便于界面直观呈现前沿）；若已有本地 `.wayfinder/` 等历史目录，直接沿用。
2. **默认本地 Markdown 跟踪器（零配置兜底）**：当项目未配置外部跟踪器时，直接落盘到：

   ```text
   .decision-map/<effort-slug>/
   ├── map.md                  # 决策地图（按上方模板）
   └── tickets/
       ├── DM-01-<slug>.md     # 每个决策子项一个文件
       └── DM-02-<slug>.md
   ```

   每个本地子项文件开头用精简元数据标明：`id`、`title`、`label`（`decision-map:*`）、`status`（`open` / `closed`）、`assignee`（认领状态，空表示未认领）、`blocked_by`（前置子项 ID 列表）；同目录 `tickets/` 内互引其他子项使用 `./DM-01-<slug>.md` 相对路径；解决后在文件末尾追加 `## 结论（Resolution）` 并将 `status` 改为 `closed`。

- **`decision-map:research` 产物存放**：在 Git 仓库中可保存至独立的调研记录文件或临时分支（如 `research/<name>`，不直接合并主干）并在子项附上指针；非 Git 项目保存在本地调研目录并附相对链接。
