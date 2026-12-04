# Upstream · 源自 Matt Pocock 的原版技能

本桶保留源自 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT 许可，详见 [上游许可副本](../../licenses/mattpocock-skills-MIT.txt)）的 17 项原版技能。目前正文保持上游英文原版，仅统一了 Codex 显示名。后续将从中挑选核心工程技能进行汉化与优化。

安装本桶：`python3 scripts/install.py <目标技能目录> --pack upstream`。

## 仅由人显式调用（User-invoked）

- **[grill-with-docs](./grill-with-docs/SKILL.md)**：A relentless interview to sharpen a plan or design, creating ADRs and glossary as you go.
- **[handoff](./handoff/SKILL.md)**：Compact the current conversation into a handoff document so another agent can continue.
- **[improve-codebase-architecture](./improve-codebase-architecture/SKILL.md)**：Explore a codebase for deep-module refactoring opportunities and surface architectural improvements.
- **[retro](./retro/SKILL.md)**：Look back over a session and improve the agent's environment (checks, standards, tooling).
- **[setup-matt-pocock-skills](./setup-matt-pocock-skills/SKILL.md)**：Configure issue tracker, triage labels, and domain docs conventions for a repository.
- **[teach](./teach/SKILL.md)**：Teach a skill or concept over multiple sessions using the current directory as a stateful workspace.
- **[triage](./triage/SKILL.md)**：Triage, verify, and classify incoming backlog requests with canonical labels.
- **[wayfinder](./wayfinder/SKILL.md)**：Map multi-session decision trees with dependent sub-issues.

## 允许模型或人调用（Model-invoked）

- **[code-review](./code-review/SKILL.md)**：Review changes since a fixed point along Standards and Spec axes in parallel.
- **[codebase-design](./codebase-design/SKILL.md)**：Shared vocabulary and principles for designing deep modules.
- **[diagnosing-bugs](./diagnosing-bugs/SKILL.md)**：Diagnosis loop for hard bugs and performance regressions.
- **[domain-modeling](./domain-modeling/SKILL.md)**：Build and sharpen a project's domain model (`GLOSSARY.md` and ADRs).
- **[grilling](./grilling/SKILL.md)**：Interview the user relentlessly in rounds along a design tree frontier.
- **[prototype](./prototype/SKILL.md)**：Build a throwaway prototype to answer a logic or UI design question.
- **[research](./research/SKILL.md)**：Investigate a question against high-trust primary sources and write cited Markdown notes.
- **[tdd](./tdd/SKILL.md)**：Test-driven development with vertical red-green slices.
- **[writing-for-agents](./writing-for-agents/SKILL.md)**：Guide for writing skills, `AGENTS.md`/`CLAUDE.md`, and agent-consumed documents.
