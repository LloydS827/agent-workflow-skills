# Boundary · 边界待解耦技能（过渡桶）

本桶暂存方法论本身高度通用、但当前正文仍包含团队 Notion 或 `to-pm` 耦合的 3 项技能。按项目重构计划，它们将在完成通用技能重构与核心上游技能筛选后统一解耦，并迁入正式开源通用桶；届时本桶将清空移除。

如需在过渡期安装本桶：`python3 scripts/install.py <目标技能目录> --pack boundary`。

## 仅由人显式调用（User-invoked）

- **[simplify](./simplify/SKILL.md)**：检验方案中哪些工作值得做，以删除测试确定本轮执行范围与验收条件（当前仍耦合 `to-notion`、`to-pm` 与 `notion-workspace-rules`）。
- **[implement](./implement/SKILL.md)**：按方案、Issue 或指定票内步骤实现软件并交付验证证据（源自 Matt 并已中文化，当前仍引用 `notion-workspace-rules` 与 `to-pm` 回写约定）。
- **[implement-all](./implement-all/SKILL.md)**：统筹整份软件执行方案，按依赖并行实现、集成并整体验收（源自 Matt `implement-spec` 并已中文化，当前仍引用 `notion-workspace-rules`、`simplify` 与 `to-pm`）。
