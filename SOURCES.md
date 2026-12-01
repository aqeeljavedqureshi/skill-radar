# Sources and selection evidence

Checked: **2026-12-01, Asia/Riyadh**. Star values were read from GitHub REST `stargazers_count`; skill paths and commit IDs were read from GitHub Git Trees. Every selected skill file was downloaded from its recorded commit and its frontmatter inspected for purpose. Descriptions are short editorial summaries. We did not install or run the 150 skills.

## Inclusion rule

1. The hosting repository has **strictly more than 20,000 stars** at review time.
2. There is public discussion or independent coverage beyond the repository README, with at least two linked attention signals per collection.
3. The selected entry has a substantive `SKILL.md` at an identifiable path.
4. The source does not advertise itself as deprecated in its current README.
5. The entry fills a useful task within one of 15 topics; copied and agent-specific mirror variants are excluded.

The star threshold and discussion evidence apply to **collections**. This does not establish independent popularity for each skill. Discussion breadth is an editorial assessment: no minimum comment count, unique-user count, sentiment score, or recent-growth measurement is claimed. Some coverage is promotional, and a discussion can be critical. The result is a curated discovery list, not a league table or benchmark.

## Verified collections

### obra/superpowers

- Repository: https://github.com/obra/superpowers
- GitHub stars at check: **330,742**
- Star source: [https://api.github.com/repos/obra/superpowers](https://api.github.com/repos/obra/superpowers)
- Skill snapshot: [22f0b463e7a5](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7)
- Selected entries: **13**
- Attention evidence: [Independent file-format audit](https://www.solosoft.dev/post/agent-skills-validator-audit/)
- Attention evidence: [Community troubleshooting](https://github.com/obra/superpowers/issues/58)

### anthropics/skills

- Repository: https://github.com/anthropics/skills
- GitHub stars at check: **202,785**
- Star source: [https://api.github.com/repos/anthropics/skills](https://api.github.com/repos/anthropics/skills)
- Skill snapshot: [e4bb5d960d87](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba)
- Selected entries: **16**
- Attention evidence: [Independent file-format audit](https://www.solosoft.dev/post/agent-skills-validator-audit/)
- Attention evidence: [Community discussion](https://github.com/anthropics/skills/discussions/1092)

### coreyhaines31/marketingskills

- Repository: https://github.com/coreyhaines31/marketingskills
- GitHub stars at check: **63,603**
- Star source: [https://api.github.com/repos/coreyhaines31/marketingskills](https://api.github.com/repos/coreyhaines31/marketingskills)
- Skill snapshot: [2bf95edb4ebd](https://github.com/coreyhaines31/marketingskills/tree/2bf95edb4ebd37198ab7fd18b99ba95c2145ec64)
- Selected entries: **26**
- Attention evidence: [Independent collection review](https://marktis.com/tools/marketingskills/)
- Attention evidence: [Community coverage](https://www.reddit.com/r/claudeskills/comments/1usn2da/46_marketing_skills_for_founders_and_product/)

### K-Dense-AI/scientific-agent-skills

- Repository: https://github.com/K-Dense-AI/scientific-agent-skills
- GitHub stars at check: **59,066**
- Star source: [https://api.github.com/repos/K-Dense-AI/scientific-agent-skills](https://api.github.com/repos/K-Dense-AI/scientific-agent-skills)
- Skill snapshot: [4c84072e38c3](https://github.com/K-Dense-AI/scientific-agent-skills/tree/4c84072e38c381581b8217a314211d24cc20a4d3)
- Selected entries: **22**
- Attention evidence: [Independent collection overview](https://repoquarry.dev/projects/scientific-agent-skills)
- Attention evidence: [Community coverage](https://www.reddit.com/r/BestGitHubRepos/comments/1x7kpaz/scientific_agent_skills_turn_any_ai_agent_into_an/)

### vercel-labs/agent-skills

- Repository: https://github.com/vercel-labs/agent-skills
- GitHub stars at check: **35,237**
- Star source: [https://api.github.com/repos/vercel-labs/agent-skills](https://api.github.com/repos/vercel-labs/agent-skills)
- Skill snapshot: [5a37a6329fba](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb)
- Selected entries: **5**
- Attention evidence: [User experience discussion](https://www.reddit.com/r/codex/comments/1r9cjba/do_agent_skills_actually_work_in_codex/)
- Attention evidence: [Adoption and naming discussion](https://github.com/vercel-labs/agent-skills/issues/112)

### alirezarezvani/claude-skills

- Repository: https://github.com/alirezarezvani/claude-skills
- GitHub stars at check: **30,712**
- Star source: [https://api.github.com/repos/alirezarezvani/claude-skills](https://api.github.com/repos/alirezarezvani/claude-skills)
- Skill snapshot: [b0f2dfc1c270](https://github.com/alirezarezvani/claude-skills/tree/b0f2dfc1c27038155a910f7bc045d68b6e583a93)
- Selected entries: **58**
- Attention evidence: [Independent collection review](https://marktis.com/tools/alirezarezvani-claude-skills/)
- Attention evidence: [Community coverage](https://www.reddit.com/r/BestGitHubRepos/comments/1wwk1zn/388_readytouse_claude_code_skills_across_20/)

### phuryn/pm-skills

- Repository: https://github.com/phuryn/pm-skills
- GitHub stars at check: **28,420**
- Star source: [https://api.github.com/repos/phuryn/pm-skills](https://api.github.com/repos/phuryn/pm-skills)
- Skill snapshot: [9af7bfd0bc47](https://github.com/phuryn/pm-skills/tree/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef)
- Selected entries: **10**
- Attention evidence: [Independent collection overview](https://repodispatch.online/en/dispatches/085-phuryn-pm-skills/)
- Attention evidence: [Community workflow discussion](https://github.com/phuryn/pm-skills/issues/46)

## Exclusions and scope choices

- **openai/skills:** 29,238 stars at research time, but its README explicitly marks the catalog deprecated. Excluded from the recommended 150. See the [deprecation notice](https://github.com/openai/skills#readme) for its successor; the successor was not qualified for this list.
- **sickn33/agentic-awesome-skills** and **ComposioHQ/awesome-claude-skills:** both cleared the star threshold during discovery. They were not needed for the final 150; a smaller selection of source collections makes provenance and duplicate checks easier. This is not a negative quality assessment.
- General frameworks, prompt lists without skill files, and individual upstream projects below the threshold are not presented as qualified skills merely because an awesome-list links to them.

## Reproducibility and limitations

[data/repositories.json](data/repositories.json) records each repository’s stars, review date, API URL, and commit. [data/skills.json](data/skills.json) records each path, commit-pinned source URL, content SHA-256, declared skill name, and description. Live folder links help readers find current installation material; immutable source links identify what was inspected.

Popularity changes. Recheck before reusing the numbers. Remote source content can change on the default branch, even while the pinned snapshot remains available. License and dependency requirements can vary within one repository. Follow each skill’s actual license and runtime instructions.
