# Maintain the catalog

[← Catalog](../README.md)

## Update a selection

1. Read GitHub repository metadata from its recorded API URL. Require `stargazers_count > 10000`.
2. Read the current README and check for deprecation or migration notices.
3. Resolve a current commit and fetch the proposed `SKILL.md` plus relevant supporting material.
4. Confirm its purpose, declared name, dependencies, and license. Exclude mirrors and copies already represented.
5. Retain two collection-level discussion or independent-coverage links. Describe them accurately; popularity is not a quality benchmark.
6. Update `data/skills.json`, `data/repositories.json`, and `data/skills.csv`, then the affected topic pages, README counts, and SOURCES.
7. Run `python scripts/validate.py` and review the rendered Markdown before publishing.

Keep at least 10 entries per topic for this edition; order each listing by repository stars. Replace entries rather than silently reducing coverage. If adding a topic, supply at least 10 distinct skills and update the validator's expected totals.

## Preserve provenance

Record the repository, exact path, commit, source digest, date, and repository star count. A branch URL is useful for current installation instructions; a commit-pinned URL identifies the inspected version.

The existing data is a dated snapshot. Do not change dates without repeating the checks. Do not label a star snapshot as weekly growth. To publish a growth ranking, collect at least two comparable dated snapshots and disclose the interval and method.

## Validation scope

The included script checks local catalog consistency, counts, metadata, CSV parity, and local link targets. It does not execute third-party skills, audit their scripts, refresh star counts, or check remote availability. Record those checks separately when performed.

## Maintain audience guidance

Keep 250 entries in the current edition and at least 10 per topic. For future editions, prioritize distinct reader needs over a fixed quota; never add overlapping entries solely to hit a number. Change edition counts and validation explicitly when expanding scope.

Maintain five role paths and 15 featured selections as a curated entry layer. For each featured skill, update the direct source links and data/featured.json together: audience, tags, inputs, outputs, setup effort, dependencies, attributed compatibility, example prompt, verification, and separate review/test dates. Read the pinned source before editing substantive claims. Null test dates mean not tested.

When changing a source, inspect deprecation/migration notices and label moves or deprecations with evidence. Do not refresh star dates as a side effect of a writing edit. Follow [evidence definitions](EVIDENCE.md) for installation and task test records.

Skill Radar is a link directory. Link each skill name to the original author's skill file or folder. Keep local pages for topic navigation and audience guidance only; do not recreate skill pages here.
