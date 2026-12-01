# Contribute a useful skill

Thank you for helping readers find practical agent workflows.

Open a pull request with:

- The skill's exact `SKILL.md` URL and a short description in your own words.
- The source repository's GitHub API star count, checked date, and commit.
- Two links showing community discussion or independent coverage of the collection.
- The topic it belongs in and which entry it should replace.
- Relevant compatibility, dependency, licensing, or deprecation notes.

The repository must have **more than 20,000 stars**. Stars and discussion qualify the collection; never imply that an individual file has its own stars. Avoid duplicated skills, renamed copies, affiliate links, and unsupported performance claims.

Update the JSON, CSV, topic page, and evidence together. Follow [maintenance instructions](docs/MAINTENANCE.md) and run:

```bash
python scripts/validate.py
```

Keep descriptions short, concrete, and useful. Credit original authors and link to their work rather than copying their skill instructions.

## Improve a reader's decision

For a featured entry, include the intended audience, search tags, best-fit task, required inputs, expected output, setup effort, dependencies, compatibility evidence, one realistic prompt, and a result check. Update the matching entry in data/featured.json. Explain how it differs from related skills. Link the skill name directly to its upstream source; do not add local skill pages or copies of SKILL.md.

Keep source-review dates separate from installation and task-test dates. Do not claim a test without a reproducible record. See [evidence labels](docs/EVIDENCE.md). Suggest new skills because they solve a distinct reader problem, not to fill a quota.
