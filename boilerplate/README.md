# Agent & instruction file boilerplate

A blank-slate reference for VS Code chat customisation files. The templates here show **what fields and sections you can use** — not a finished demo. Copy the file that matches what you want to build, fill it in, drop it under `.github/agents/` or `.github/instructions/` in your repo, and the chat picker will pick it up.

## What's in this folder

```
boilerplate/
  agents/
    blank.agent.md          ← every supported frontmatter field, every common body section, all commented
    minimal.agent.md        ← the smallest valid agent file (good starting point for a new agent)
    router.agent.md         ← multi-role router skeleton (delegates to other agents)
  instructions/
    blank.instructions.md   ← every supported frontmatter field + common body sections, all commented
    minimal.instructions.md ← the smallest valid instructions file
```

## The two file types in one minute

**Agent files** (`*.agent.md` under `.github/agents/`)
Define a selectable agent that appears in the chat picker. Each file describes one agent: its name, when to use it, which tools it can call, and how it should behave. The body is the agent's system prompt.

**Instruction files** (`*.instructions.md` under `.github/instructions/`)
Provide shared grounding context that applies to chat — either globally or to specific files via an `applyTo` glob. Agents see these automatically when they apply. Good for "things the agent should always know" — coding conventions, domain glossaries, role contracts, pricing tables, naming rules.

## How to use the blank templates

1. Open `blank.agent.md` or `blank.instructions.md`. Every supported frontmatter key and every common body section is included, with an HTML comment above it explaining what it does and when to use it.
2. Delete the keys and sections you don't need.
3. Rename the file (keep the `.agent.md` or `.instructions.md` suffix) and drop it under `.github/agents/` or `.github/instructions/` in your repo.
4. If you just want the smallest possible file to start from, copy `minimal.agent.md` or `minimal.instructions.md` instead.

## Folder layout in a target repo

```
<your-repo>/
  .github/
    agents/
      <your-agent-name>.agent.md
    instructions/
      <your-topic>.instructions.md
```

Multiple files in either folder are fine — the picker lists every `*.agent.md` it finds, and every `*.instructions.md` whose `applyTo` glob matches the current chat context contributes to the grounding.

## A note on syntax

- Frontmatter is YAML, fenced by `---` on its own line at the top.
- The body is regular Markdown.
- HTML comments (`<!-- … -->`) inside the body are stripped when the file is sent to the model, so they're safe places to leave notes for the human editor.
- Backticks around field names, file paths, and trigger phrases in your agent body help the model take them literally.

## When you're ready for a worked example

Once you've got the shape, look at `karen-demo/odds-pricing-svc/.github/` in this repo for a fully-filled-in set of four agents and five instruction files wired together as a platform-concierge demo. Use it to see how the schema slots get used in practice.
