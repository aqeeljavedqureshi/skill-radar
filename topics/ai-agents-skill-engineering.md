# 🤖 AI agents & skill engineering

[← Browse all topics](../README.md#explore-by-topic) · [How to install](../docs/GETTING_STARTED.md) · [Selection evidence](../SOURCES.md)

Create reusable skills and reliable agent systems with clear tools, handoffs, and evaluations.

**10 skills · repository stars checked 2026-12-01 (Riyadh).** Stars belong to the source collection, not the individual skill.

| Skill | Use it to | Source collection · stars |
|---|---|---|
| [skill-creator](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/skill-creator/SKILL.md) | Create skills and evaluate their behavior and triggering reliability. | [anthropics/skills](https://github.com/anthropics/skills) · **202,785** |
| [mcp-builder](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/mcp-builder/SKILL.md) | Design MCP servers that expose useful external-service tools. | [anthropics/skills](https://github.com/anthropics/skills) · **202,785** |
| [claude-api](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/claude-api/SKILL.md) | Develop integrations using the Claude API and SDK. | [anthropics/skills](https://github.com/anthropics/skills) · **202,785** |
| [writing-skills](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-skills/SKILL.md) | Develop and test reusable agent instructions before distribution. | [obra/superpowers](https://github.com/obra/superpowers) · **330,742** |
| [agent-designer](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/skills/agent-designer/SKILL.md) | Design agent roles, tools, coordination, and execution topology. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |
| [agent-workflow-designer](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/skills/agent-workflow-designer/SKILL.md) | Structure agent pipelines, handoffs, context, and failure handling. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |
| [rag-architect](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/skills/rag-architect/SKILL.md) | Plan document retrieval, embeddings, chunking, and retrieval evaluation. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |
| [agent-regression-evals](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/skills/agent-regression-evals/SKILL.md) | Compare agent changes against baselines using repeated evaluations. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |
| [agent-run-forensics](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/skills/agent-run-forensics/SKILL.md) | Check recorded agent activity against claims about completed work. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |
| [prompt-governance](https://github.com/alirezarezvani/claude-skills/blob/b0f2dfc1c27038155a910f7bc045d68b6e583a93/engineering/prompt-governance/skills/prompt-governance/SKILL.md) | Manage production prompt versions, evaluations, and release processes. | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) · **30,712** |

## Try one

Choose a skill above and read its source. Open the corresponding folder below for its supporting scripts, references, and licensing. Follow the collection’s installation guide; do not copy only `SKILL.md` if it references other files.

- **skill-creator**: [skill folder](https://github.com/anthropics/skills/tree/main/skills/skill-creator) · [collection setup](https://github.com/anthropics/skills#readme)
- **mcp-builder**: [skill folder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) · [collection setup](https://github.com/anthropics/skills#readme)
- **claude-api**: [skill folder](https://github.com/anthropics/skills/tree/main/skills/claude-api) · [collection setup](https://github.com/anthropics/skills#readme)
- **writing-skills**: [skill folder](https://github.com/obra/superpowers/tree/main/skills/writing-skills) · [collection setup](https://github.com/obra/superpowers#readme)
- **agent-designer**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/agent-designer) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)
- **agent-workflow-designer**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/agent-workflow-designer) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)
- **rag-architect**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/rag-architect) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)
- **agent-regression-evals**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/agent-regression-evals) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)
- **agent-run-forensics**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/agent-run-forensics) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)
- **prompt-governance**: [skill folder](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/prompt-governance/skills/prompt-governance) · [collection setup](https://github.com/alirezarezvani/claude-skills#readme)

## Give the agent context

```text
Use the installed <skill-name> skill for this task:
Goal: <the outcome I need>
Inputs: <files, links, or project context>
Constraints: <scope, tools, budget, and permissions>
Deliverable: <the artifact or change I expect>
Verification: <how we will know the result is correct>
```

Descriptions summarize the source instructions; they are not execution benchmarks. Tool access and dependencies vary by skill.
