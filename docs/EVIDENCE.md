# Evidence, compatibility, and freshness

[← Skill Radar](../README.md) · [Source selection](../SOURCES.md)

## Read the labels

| Label | What it establishes | What it does not establish |
|---|---|---|
| Source inspected | A real skill file was read at a recorded commit | Successful installation or task execution |
| Author-reported compatibility | The source claims support or describes a required host/tool | Skill Radar tested that combination |
| Source-inferred requirements | Requirements were derived from instructions and referenced tools | An exhaustive dependency audit |
| Installation tested | A recorded agent/version successfully loaded the skill | Useful output on a real task |
| Task tested | A recorded task was run against explicit acceptance criteria | General superiority across other tasks |
| Not tested | No such test has been performed by this catalog | A failure or negative quality judgment |

The current catalog has source inspection evidence. **No installation or task-execution tests are claimed.** Featured metadata records expose null test dates in [featured.json](../data/featured.json), rather than presenting missing tests as passes.

## Read the dates

Repository star checks, source reviews, installation tests, and task tests are separate events. Featured-entry review dates refer to the pinned source snapshot. They do not mean the upstream default branch was freshly audited. The star snapshot remains dated 1 December 2026.

Future lifecycle labels should include **active at review**, **moved**, **deprecated**, or **status not rechecked**, with a dated source link. Do not infer maintenance status from stars. When a source moves or deprecates a skill, label the affected entry and link the notice before suggesting a replacement.

## Record a real test

For an installation or task test, record: source commit, date, agent/version, model, operating system, dependencies, input fixture, expected result, observed result, limitations, and reviewer. Remove secrets and private data from fixtures. Update the listing and machine-readable record together.

Setup effort labels are editorial estimates: low means a supplied-context exercise mainly uses instructions; moderate means project access or local helpers; higher means a specialized environment or multiple services. Account requirements and paid usage depend on the actual host and optional integrations.

## Popularity is a separate signal

Repository stars and public coverage qualify the source collection, not every skill within it. Neither signal measures skill quality, installation success, or recent growth. The featured selection is an editorial starting point, not a scored ranking.
