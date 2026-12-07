# Boundary · 边界待解耦技能（过渡桶）

本桶暂存当前仍含团队 Notion 或 `to-pm` 耦合的 **2 项软件实现技能**（`implement`、`implement-all`）。按项目重构计划，它们将在后续与 `skills/upstream/` 中剩余的软件编码类技能一并解耦改造（拟采用 `cavsw-` 前缀归类）；届时本桶将清空移除。

> 注：原 `simplify` 已完成五步工作法重构并彻底剥离 Notion／`to-pm` 耦合，迁入 [skills/core/cav-simplify](../core/cav-simplify/SKILL.md)（「方案精简」）。

如需在过渡期安装本桶：`python3 scripts/install.py <目标技能目录> --pack boundary`。

## 仅由人显式调用（User-invoked）

- **[implement](./implement/SKILL.md)**：按方案、Issue 或指定票内步骤实现软件并交付验证证据（源自 Matt 并已中文化，当前仍引用 `notion-workspace-rules` 与 `to-pm` 回写约定）。
- **[implement-all](./implement-all/SKILL.md)**：统筹整份软件执行方案，按依赖并行实现、集成并整体验收（源自 Matt `implement-spec` 并已中文化，当前仍引用 `notion-workspace-rules`、`cav-simplify` 与 `to-pm`）。
