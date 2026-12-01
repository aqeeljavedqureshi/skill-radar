# systematic-debugging

[← Starter paths](../STARTER_PATHS.md) · [All topics](../../README.md#explore-by-topic)

**For:** Developers · **Tags:** Debugging, tests, root cause

Investigate root causes before changing code.

| Decision | Guidance |
|---|---|
| Best for | A reproducible failure or unexplained application behavior |
| Bring these inputs | Reproduction steps, error logs, relevant code, and recent changes |
| Expected output | Evidence for a root cause, a focused fix, and a regression check |
| Setup effort | Moderate — needs a runnable project |
| Dependencies | Shell, repository files, and the project's test/runtime dependencies |
| Compatibility | Superpowers host-specific installation; commands depend on the project |

## Try it

Use the [collection setup guide](https://github.com/obra/superpowers#readme). Inspect the [complete skill folder](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) and install referenced resources as needed. This card is a task guide, not a replacement for the upstream installation instructions.

```text
Use systematic-debugging on this failing checkout test. Reproduce it, test one hypothesis at a time, and show evidence before proposing a fix.
```

**Check the result:** Repeat the original reproduction and run the relevant regression tests.

## Evidence and freshness

- [Inspected source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) · [collection popularity evidence](../../SOURCES.md).
- Source reviewed: **2026-12-01**, at the catalog's pinned commit. This is not a new default-branch audit.
- Installation tested: **not tested**. Task execution tested: **not tested**.
- Compatibility is author-reported or inferred from stated tool requirements, not verified by Skill Radar.
- Setup effort is an editorial estimate, not a measured duration. See [evidence labels](../../docs/EVIDENCE.md).
