# Start with one useful skill

[← Catalog](../README.md)

A skill is a folder of reusable agent instructions, usually headed by `SKILL.md`, with optional scripts, templates, and references. This catalog links to those folders; it does not bundle or install them.

## Your first skill in five minutes

This is a short exercise **after setup**, not a promise that installation takes five minutes. Use [doc-coauthoring](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring/SKILL.md) for a task that does not need a codebase or external account.

1. Open the linked original skill and the [author's setup guide](https://github.com/anthropics/skills#readme). Install the skill for a supported host, including required resources.
2. Confirm your agent can load `doc-coauthoring`. If it cannot, resolve installation first.
3. Paste the example below and answer the skill's relevant questions.
4. Ask a fresh reader to identify the decision, owner, and next step. Revise unclear parts.

```text
Use doc-coauthoring to help draft a one-page proposal.
Audience: our five-person support team.
Problem: urgent cases get lost between shifts.
Proposal: a 10-minute handoff at 9 AM each workday.
Owner: the incoming shift lead.
Constraint: use our existing ticket board; no new software.
Output: a short draft explaining the problem, proposed routine,
responsibilities, and a two-week trial.
Ask about missing facts. Do not invent evidence of improvement.
```

**Expected result:** a readable proposal plus any unresolved questions. Success means an unfamiliar reader understands what is proposed and what the trial should measure. This is an illustrative exercise; Skill Radar has not executed it.

Next, choose an [audience path](../guides/STARTER_PATHS.md) or a [specific goal](../guides/GOALS.md).

## Choose and inspect

1. Pick the topic closest to your actual task.
2. Read the linked skill instructions and supporting files.
3. Check the source collection's installation instructions for your agent.
4. Install one relevant skill or a small coherent bundle.
5. Try it on a bounded task and inspect its output.

## Installation routes

These examples come from the collections' setup guides. Run terminal commands in your own project, not in a chat message. The interactive installer lets you choose skills and supported agents; confirm its displayed choices before proceeding.

For Vercel's collection:

```bash
npx skills add vercel-labs/agent-skills
```

For the engineering and business collection:

```bash
npx skills add alirezarezvani/claude-skills
```

For Superpowers in Claude Code, enter this inside Claude Code:

```text
/plugin install superpowers@claude-plugins-official
```

Other agents have different setup steps. Use [Superpowers installation](https://github.com/obra/superpowers#installation), and follow the README linked from each topic for other collections. A collection's plugin may supply hooks or shared resources that copying one folder would omit.

For manual installation, follow your agent's documented skill location and copy the whole required skill folder, including referenced resources. Directory names and declared skill names can differ; this catalog displays the declared name. Restart or reload the agent if its documentation requires that.

## Ask for a concrete result

```text
Use the installed skill for this task.
Goal: review the React checkout flow for performance problems.
Inputs: src/checkout and the existing project conventions.
Scope: inspect and propose changes first.
Output: prioritized findings with file references and suggested fixes.
Verification: explain how to reproduce and measure each issue.
```

Replace the goal and inputs for writing, product, business, or research work. Skill instructions do not replace the context you supply.

## Common problems

| Problem | What to check |
|---|---|
| Skill does not load | Agent support, installation path, declared name, and reload requirements |
| Referenced script is missing | Install supporting files or the collection's complete plugin |
| It needs an external service | Read its account, API, credential, and pricing requirements |
| Output is generic | Supply actual inputs, constraints, examples, and success criteria |
| Skills conflict | Keep the smallest relevant set and state which workflow to follow |

Compatibility depends on the host, tools, and dependencies. The catalog verifies source presence and metadata, not runtime behavior across every agent. Review instructions and executable files before granting access to important projects.
