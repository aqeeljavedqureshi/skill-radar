# process-mapper

[← Starter paths](../STARTER_PATHS.md) · [All topics](../../README.md#explore-by-topic)

**For:** Business users · **Tags:** Operations, process mapping, bottlenecks

Document workflows, handoffs, and process improvement opportunities.

| Decision | Guidance |
|---|---|
| Best for | Finding where work waits across a business process |
| Bring these inputs | Steps, owners, handoffs, timestamps, and known exceptions |
| Expected output | A process map and evidence-based bottleneck analysis |
| Setup effort | Moderate — local scripts |
| Dependencies | Python helper scripts and usable process or timing data |
| Compatibility | Source lists Claude Code, Codex CLI, Cursor, Antigravity, OpenCode, and Gemini CLI; author-reported only |

## Try it

Use the [collection setup guide](https://github.com/alirezarezvani/claude-skills#readme). Inspect the [complete skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/business-operations/skills/process-mapper) and install referenced resources as needed. This card is a task guide, not a replacement for the upstream installation instructions.

```text
Use process-mapper on this vendor-onboarding log. Separate work time from waiting time and identify the largest delay with supporting records.
```

**Check the result:** Walk through the map with process owners and verify timing assumptions against the original log.

## Evidence and freshness

- [Inspected source](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/business-operations/skills/process-mapper/SKILL.md) · [collection popularity evidence](../../SOURCES.md).
- Source reviewed: **2026-12-01**, at the catalog's pinned commit. This is not a new default-branch audit.
- Installation tested: **not tested**. Task execution tested: **not tested**.
- Compatibility is author-reported or inferred from stated tool requirements, not verified by Skill Radar.
- Setup effort is an editorial estimate, not a measured duration. See [evidence labels](../../docs/EVIDENCE.md).
