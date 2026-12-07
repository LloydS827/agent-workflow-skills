# Upstream · 源自 Matt Pocock 的原版技能

本桶保留尚未汉化改造的 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT 许可，详见 [上游许可副本](../../licenses/mattpocock-skills-MIT.txt)）英文原版技能（当前剩余 13 项），仅统一了 Codex 显示名。

> 注：原 `grilling`、`grill-with-docs`、`domain-modeling` 与上游新增的 `grill-me` 已对齐 `v1.3.2` 合并优化为 `cav-grill-me`，原 `wayfinder` 已优化并更名为 `cav-decision-map`，统一迁入 [skills/core/](../core/README.md)。本桶内尚未改造的英文原版（如 `improve-codebase-architecture`、`triage`）正文仍保留上游原名引用，待后续批次改造时一并更新。

安装本桶：`python3 scripts/install.py <目标技能目录> --pack upstream`。

## 仅由人显式调用（User-invoked）

- **[handoff](./handoff/SKILL.md)**：Compact the current conversation into a handoff document so another agent can continue.
- **[improve-codebase-architecture](./improve-codebase-architecture/SKILL.md)**：Explore a codebase for deep-module refactoring opportunities and surface architectural improvements.
- **[retro](./retro/SKILL.md)**：Look back over a session and improve the agent's environment (checks, standards, tooling).
- **[setup-matt-pocock-skills](./setup-matt-pocock-skills/SKILL.md)**：Configure issue tracker, triage labels, and domain docs conventions for a repository.
- **[teach](./teach/SKILL.md)**：Teach a skill or concept over multiple sessions using the current directory as a stateful workspace.
- **[triage](./triage/SKILL.md)**：Triage, verify, and classify incoming backlog requests with canonical labels.

## 允许模型或人调用（Model-invoked）

- **[code-review](./code-review/SKILL.md)**：Review changes since a fixed point along Standards and Spec axes in parallel.
- **[codebase-design](./codebase-design/SKILL.md)**：Shared vocabulary and principles for designing deep modules.
- **[diagnosing-bugs](./diagnosing-bugs/SKILL.md)**：Diagnosis loop for hard bugs and performance regressions.
- **[prototype](./prototype/SKILL.md)**：Build a throwaway prototype to answer a logic or UI design question.
- **[research](./research/SKILL.md)**：Investigate a question against high-trust primary sources and write cited Markdown notes.
- **[tdd](./tdd/SKILL.md)**：Test-driven development with vertical red-green slices.
- **[writing-for-agents](./writing-for-agents/SKILL.md)**：Guide for writing skills, `AGENTS.md`/`CLAUDE.md`, and agent-consumed documents.
