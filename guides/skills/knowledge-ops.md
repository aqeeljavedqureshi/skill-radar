# knowledge-ops

[← Starter paths](../STARTER_PATHS.md) · [All topics](../../README.md#explore-by-topic)

**For:** Business users · **Tags:** SOPs, runbooks, knowledge management

Generate and audit operational procedures, runbooks, and knowledge bases.

| Decision | Guidance |
|---|---|
| Best for | Creating or cleaning up operational procedures |
| Bring these inputs | Existing procedures, named owners, inputs, outcomes, and escalation rules |
| Expected output | SOP drafts, completeness findings, and knowledge-base hygiene results |
| Setup effort | Moderate — local scripts |
| Dependencies | Python helper scripts and local document access; inspect source setup before running |
| Compatibility | Source lists Claude Code, Codex CLI, Cursor, Antigravity, OpenCode, and Gemini CLI; author-reported only |

## Try it

Use the [collection setup guide](https://github.com/alirezarezvani/claude-skills#readme). Inspect the [complete skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/business-operations/skills/knowledge-ops) and install referenced resources as needed. This card is a task guide, not a replacement for the upstream installation instructions.

```text
Use knowledge-ops to audit these three onboarding procedures. Find missing owners, verification steps, and escalation paths. Propose edits before applying them.
```

**Check the result:** Have an operator follow the procedure and verify that each step has an observable outcome.

## Evidence and freshness

- [Inspected source](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/business-operations/skills/knowledge-ops/SKILL.md) · [collection popularity evidence](../../SOURCES.md).
- Source reviewed: **2026-12-01**, at the catalog's pinned commit. This is not a new default-branch audit.
- Installation tested: **not tested**. Task execution tested: **not tested**.
- Compatibility is author-reported or inferred from stated tool requirements, not verified by Skill Radar.
- Setup effort is an editorial estimate, not a measured duration. See [evidence labels](../../docs/EVIDENCE.md).
