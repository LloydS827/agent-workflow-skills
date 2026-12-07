# Upstream · 源自 Matt Pocock 的原版技能

本桶保留尚未汉化改造的 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT 许可，详见 [上游许可副本](../../licenses/mattpocock-skills-MIT.txt)）英文原版技能（当前剩余 10 项），仅统一了 Codex 显示名。

> 注：原 `grilling`、`grill-with-docs`、`domain-modeling` 与上游 `grill-me` 已合并优化为 `cav-grill-me`（方案推敲），`wayfinder` 已更名优化为 `cav-decision-map`（决策地图），`handoff`、`research`、`teach` 与上游新增 `wait-what` 已改造为 `cav-handoff`（会话交接）、`cav-research`（一手调研）、`cav-teach`（专题导学）与 `cav-wait-what`（通俗重讲），统一迁入 [skills/core/](../core/README.md)。本桶内尚未改造的英文原版（以软件工程／编码类为主）暂保留上游原名引用，待后续批次统一处理。

安装本桶：`python3 scripts/install.py <目标技能目录> --pack upstream`。

## 仅由人显式调用（User-invoked）

- **[improve-codebase-architecture](./improve-codebase-architecture/SKILL.md)**：Explore a codebase for deep-module refactoring opportunities and surface architectural improvements.
- **[retro](./retro/SKILL.md)**：Look back over a session and improve the agent's environment (checks, standards, tooling).
- **[setup-matt-pocock-skills](./setup-matt-pocock-skills/SKILL.md)**：Configure issue tracker, triage labels, and domain docs conventions for a repository.
- **[triage](./triage/SKILL.md)**：Triage, verify, and classify incoming backlog requests with canonical labels.

## 允许模型或人调用（Model-invoked）

- **[code-review](./code-review/SKILL.md)**：Review changes since a fixed point along Standards and Spec axes in parallel.
- **[codebase-design](./codebase-design/SKILL.md)**：Shared vocabulary and principles for designing deep modules.
- **[diagnosing-bugs](./diagnosing-bugs/SKILL.md)**：Diagnosis loop for hard bugs and performance regressions.
- **[prototype](./prototype/SKILL.md)**：Build a throwaway prototype to answer a logic or UI design question.
- **[tdd](./tdd/SKILL.md)**：Test-driven development with vertical red-green slices.
- **[writing-for-agents](./writing-for-agents/SKILL.md)**：Guide for writing skills, `AGENTS.md`/`CLAUDE.md`, and agent-consumed documents.
