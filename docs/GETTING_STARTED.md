# Start with one useful skill

[← Catalog](../README.md)

A skill is a folder of reusable agent instructions, usually headed by `SKILL.md`, with optional scripts, templates, and references. This catalog links to those folders; it does not bundle or install them.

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
