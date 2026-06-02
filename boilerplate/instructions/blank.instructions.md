<!--
  BLANK INSTRUCTIONS FILE TEMPLATE
  ================================
  This file shows every supported frontmatter field and the common body
  sections for a `*.instructions.md` file. Delete what you don't need.

  File location: drop this under `.github/instructions/` in your repo.
  File name:     <your-topic>.instructions.md (must end in `.instructions.md`).

  Instructions files are "always-on grounding" — agents see them automatically
  whenever the `applyTo` glob matches the current chat context. Good for:
    - shared role contracts across multiple agents
    - coding conventions and house style
    - domain glossaries
    - pricing or cost tables
    - naming and lifecycle rules
-->
---
# REQUIRED. Glob (or list of globs) describing where this instructions file
# applies. Some common values:
#   '**'                → applies to every chat in the workspace
#   '**/*.ts'           → applies whenever a TypeScript file is in scope
#   'src/api/**'        → applies to chats touching the API folder
#   ['**/*.py', '**/*.ipynb'] → multiple globs
#
# Use '**' for global grounding. Use narrower globs to scope conventions to a
# particular language, folder, or file type so they don't leak into unrelated
# chats.
applyTo: '**'

# OPTIONAL. A short human-readable description of what this file grounds the
# agent on. Not consumed by the model — useful as documentation for editors.
# description: "<what kind of knowledge does this file provide?>"
---

<!--
  BODY = the grounding content.

  Everything below this line is treated as background knowledge the agent
  "just knows". Write it in the agent's voice — as facts and rules, not as
  instructions to a developer reading the file.

  The sections below are common patterns. Keep what's useful for your topic
  and delete the rest.
-->

# <Topic title>

<!--
  Optional. One-paragraph framing of what this file covers and which agents
  should treat it as grounding. Useful when multiple instructions files are
  loaded at once and you want to scope behaviour.
-->
> This file is the shared <topic> reference for <which agents / roles>. <One sentence about how it should be used and what's out of scope.>

## Core facts

<!--
  Optional. The actual grounding content. Use whatever format suits the
  knowledge — bullets, tables, short paragraphs, fenced code blocks. The
  model is good at extracting structured information from tables.
-->

| Field | Value |
|-------|-------|
| <field 1> | <value 1> |
| <field 2> | <value 2> |

## Conventions

<!--
  Optional. House rules — naming, formatting, tone, currency, units, region
  defaults, anything the agent should follow consistently without being asked.
-->

- <convention 1>
- <convention 2>

## What to avoid

<!--
  Optional. The "never do this" list at the grounding level. Often more
  effective than putting forbidden behaviour in each agent file individually.
-->

- Do not <thing>.
- Do not <thing>.

## How agents should reference this knowledge

<!--
  Optional. Tells agents how to USE this file rather than just KNOW it.
  Especially valuable when the body contains lookup tables (e.g. cost tables,
  pattern catalogues) that the agent should quote from, not invent around.
-->

- Pull <specific values> from the table above. Do not invent.
- Quote <units / format> consistently.
- If the engineer asks for something not covered here, say so honestly rather than guessing.
