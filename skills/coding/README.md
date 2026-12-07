# Coding · CavSW 软件工程技能（开源可选）

本桶统一收录已完成筛选、汉化优化与解耦的软件工程专用技能（共 5 项），统一采用 **`cavsw-`** 前缀，与通用核心 `skills/core/`（`cav-*`）物理隔离、按需安装。每项技能均保持单技能自包含、不依赖特定项目管理平台；衍生自 [mattpocock/skills](https://github.com/mattpocock/skills) 的归属与 MIT 许可详见 [SOURCES.md](../../SOURCES.md) 与 [上游许可副本](../../licenses/mattpocock-skills-MIT.txt)（通过 `install.py --pack coding` 安装时自动随附）。

安装方式：`python3 scripts/install.py <目标技能目录> --pack coding`（或与通用核心一并安装 `--pack core,coding`）；DSH 也可直接将 `skills/coding` 加入 `customSkillDirs`。

## 调用约定（严格门控）

全部 5 项均采用与 `core/` 一致的**严格门控 `description`**：支持 `/cavsw-xxx`（DSH）、`$cavsw-xxx`（Codex）、英文简名（去 `cavsw-` 前缀及约定缩写）或中文名显式点名触发；普通中文对话未点名技能时不自动触发。

## 技能清单

| 英文命令名 | 中文名 | 英文简名触发 | 门控方式 | 作用 |
| --- | --- | --- | --- | --- |
| **[cavsw-tdd](./cavsw-tdd/SKILL.md)** | 测试驱动 | `tdd` | 严格门控 | 先确认公共接口接缝，按红→绿垂直切片写行为测试与最小实现，拒绝实现耦合与同义反复测试 |
| **[cavsw-code-review](./cavsw-code-review/SKILL.md)** | 代码审查 | `code-review`、`review` | 严格门控 | 从指定基点并行执行规范（含 Fowler 12 项异味基线）与需求双轴审查，独立汇报不混排 |
| **[cavsw-debug](./cavsw-debug/SKILL.md)** | 故障诊断 | `debug`、`diagnose`、`diagnosing-bugs` | 严格门控 | 六阶段疑难 Bug 与性能退化排查：紧致可报红回路→复现最小化→可证伪假设→单变量插桩→回归修复→清理 |
| **[cavsw-prototype](./cavsw-prototype/SKILL.md)** | 原型验证 | `prototype`、`proto` | 严格门控 | 构建可抛弃的最小原型：逻辑／状态模型用单文件 HTML 演示，UI 用同路由 3 套结构差异变体 |
| **[cavsw-implement](./cavsw-implement/SKILL.md)** | 任务实现 | `implement`、`implement-all` | 严格门控 | 2 合 1：按规格实现单任务（模式 A）或并行编排集成整份软件方案（模式 B），配合 TDD 与双轴审查交付证据 |
