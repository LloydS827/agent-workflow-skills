# Notion · 团队自用套件（不推荐社区默认安装）

本桶存放与维护者／团队个人工作流及 **Notion MCP** 强绑定的技能，包含固定的项目主页四区布局、方案存档约定及 Issues／Milestones 双库结构。

> **安装说明**：本桶属于团队自用层，默认安装（`--pack core`）**不会**包含这些技能，也不推荐外部社区用户直接安装。如确需复用整套 Notion 工作流，请显式指定 `python3 scripts/install.py <目标技能目录> --pack notion`。

## 仅由人显式调用（User-invoked）

- **[init-notion-project](./init-notion-project/SKILL.md)**：为新项目建立 Notion 主页，或补齐已有主页的缺项，返回项目主页链接。
- **[to-notion](./to-notion/SKILL.md)**：把讨论和证据整理为待简化的候选方案，或在 Notion 原页更新技术决定与阶段结论。
- **[to-pm](./to-pm/SKILL.md)**：将 `cav-simplify` 定稿的执行方案拆成可领取的 Issue 和可操作的 ticket，或回写已有任务与里程碑。

## 允许模型或人调用（Model-invoked）

- **[notion-workspace-rules](./notion-workspace-rules/SKILL.md)**：承载原共享参考（项目布局与记录写入约定），供上述 Notion 技能按需调用，保证单技能自包含。
