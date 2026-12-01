# Choose your starter path

[← Skill Radar](../README.md) · [Choose by goal](GOALS.md) · [Compare similar skills](COMPARISONS.md)

New to skills? Start with the [five-minute first exercise](../docs/GETTING_STARTED.md#your-first-skill-in-five-minutes). The time estimate assumes you already have a working agent and have installed the skill.

These are editorial starter selections, not a performance ranking. Use one skill at the stage where it helps. The bundles are reading and workflow suggestions, not automated chains or one-command installers.

## Developers

| Situation | Skill | Supply → receive |
|---|---|---|
| Decide what to build | [brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) | Idea and constraints → agreed design |
| Investigate a failure | [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) | Reproduction and logs → root-cause evidence |
| Improve React performance | [React best practices](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/SKILL.md) | Components and symptoms → prioritized review |

**Start:** use brainstorming for an unclear new feature, debugging for an existing failure, or React guidance for a performance review. Add testing and completion verification from the [engineering workflow comparison](COMPARISONS.md#testing-and-debugging) when implementing. This bundle spans two collections; use each collection's host-specific setup.

## Product managers

| Stage | Skill | Supply → receive |
|---|---|---|
| Learn from customers | [interview-script](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/interview-script/SKILL.md) | Research objective → interview guide |
| Decide priorities | [prioritize-features](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-product-discovery/skills/prioritize-features/SKILL.md) | Backlog and evidence → ranked shortlist |
| Define delivery scope | [create-prd](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/create-prd/SKILL.md) | Product decisions → concise PRD |

**Suggested order:** interview preparation, actual research, prioritization, then requirements. Pass real findings between stages; the skills do not conduct customer interviews or validate demand for you. All three are in PM Skills, but plugin packaging can differ by domain.

## Marketers and creators

| Stage | Skill | Supply → receive |
|---|---|---|
| Establish positioning | [product-marketing](https://github.com/coreyhaines31/marketingskills/blob/2bf95edb4ebd37198ab7fd18b99ba95c2145ec64/skills/product-marketing/SKILL.md) | Product and customer facts → shared context |
| Write the page | [copywriting](https://github.com/coreyhaines31/marketingskills/blob/2bf95edb4ebd37198ab7fd18b99ba95c2145ec64/skills/copywriting/SKILL.md) | Brief and proof points → page draft |
| Improve an existing page | [cro](https://github.com/coreyhaines31/marketingskills/blob/2bf95edb4ebd37198ab7fd18b99ba95c2145ec64/skills/cro/SKILL.md) | Page and conversion goal → prioritized hypotheses |

**Suggested order:** establish the shared context first; then choose drafting or diagnosis. Marketing Skills uses a shared context file, so check it when changing the audience or offer. Analytics accounts are optional for the supplied-content examples, not included with installation.

## Business users

| Need | Skill | Supply → receive |
|---|---|---|
| Explain a decision | [doc-coauthoring](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring/SKILL.md) | Notes and audience → clear proposal |
| Document a procedure | [knowledge-ops](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/business-operations/skills/knowledge-ops/SKILL.md) | Steps and owners → SOP or runbook |
| Find workflow delays | [process-mapper](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/business-operations/skills/process-mapper/SKILL.md) | Handoffs and timing data → bottleneck analysis |

**Start:** doc-coauthoring has the lowest setup burden for the example. The other two use local helper scripts; arrange a supported environment before expecting automated checks. Use an operational owner to validate the procedure or map.

## Researchers

| Need | Skill | Supply → receive |
|---|---|---|
| Synthesize evidence | [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/literature-review/SKILL.md) | Question and eligibility rules → sourced review |
| Check references | [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/citation-management/SKILL.md) | Titles or DOIs → verified bibliography |
| Analyze observations | [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/statistical-analysis/SKILL.md) | Data and study design → analysis with uncertainty |

**Start:** choose the task you have now; these are not a compulsory sequence. Prepare the documented Python environment and required network access. Human review remains necessary for study eligibility, claim support, assumptions, and interpretation.

## Team leads

Pilot one relevant path on a representative task before standardizing it. Record the agent/model version, installed source commit, input, expected output, result, and reviewer. Compare with the team's current workflow. Keep only the skills that add measurable value.

Treat related skills as alternatives until you have a reason to combine them. See [comparisons](COMPARISONS.md) and [evidence labels](../docs/EVIDENCE.md). No starter bundle in this catalog has been execution-tested.
