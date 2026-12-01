# citation-management

[← Starter paths](../STARTER_PATHS.md) · [All topics](../../README.md#explore-by-topic)

**For:** Researchers · **Tags:** Citations, BibTeX, DOI verification

Verify and organize scholarly references and bibliographies.

| Decision | Guidance |
|---|---|
| Best for | Checking references or preparing a bibliography |
| Bring these inputs | DOIs, titles, existing references, and desired citation format |
| Expected output | Verified metadata, unresolved-reference flags, and BibTeX records |
| Setup effort | Moderate — Python and network |
| Dependencies | Python 3.9+ with requests; scholarly for Google Scholar; database network access; some higher-rate options use credentials |
| Compatibility | Collection reports open Agent Skills host support; required tools vary by host; not tested here |

## Try it

Use the [collection setup guide](https://github.com/K-Dense-AI/scientific-agent-skills#readme). Inspect the [complete skill folder](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/citation-management) and install referenced resources as needed. This card is a task guide, not a replacement for the upstream installation instructions.

```text
Use citation-management to verify these ten DOIs and generate BibTeX. Flag unresolved records and show the metadata source for each.
```

**Check the result:** Compare titles, authors, dates, and identifiers with authoritative records; a valid DOI does not prove a claim.

## Evidence and freshness

- [Inspected source](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/citation-management/SKILL.md) · [collection popularity evidence](../../SOURCES.md).
- Source reviewed: **2026-12-01**, at the catalog's pinned commit. This is not a new default-branch audit.
- Installation tested: **not tested**. Task execution tested: **not tested**.
- Compatibility is author-reported or inferred from stated tool requirements, not verified by Skill Radar.
- Setup effort is an editorial estimate, not a measured duration. See [evidence labels](../../docs/EVIDENCE.md).
