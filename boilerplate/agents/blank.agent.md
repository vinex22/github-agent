<!--
  BLANK AGENT FILE TEMPLATE
  =========================
  This file shows every supported frontmatter field and every common body
  section for a `*.agent.md` file. Delete what you don't need.

  File location: drop this under `.github/agents/` in your repo.
  File name:     <your-agent-name>.agent.md (must end in `.agent.md`).
-->
---
# REQUIRED. The agent's identifier. Lowercase, hyphenated. This is what shows
# up in the chat picker and what other agents reference in their `agents:` list.
name: "<agent-name>"

# REQUIRED. One or two sentences describing what the agent does and when to
# pick it. The picker uses this to help the engineer choose; downstream agents
# use it to decide whether to delegate. Start with "Use when: …" if you want
# routing-friendly phrasing.
description: "<one or two sentences — what does this agent do, and when should it be selected?>"

# OPTIONAL. The tool capabilities this agent is allowed to use. Common values:
#   - read     → read files in the workspace
#   - search   → grep / file search across the workspace
#   - agent    → delegate to another agent listed under `agents:` below
#   - edit     → modify files
#   - terminal → run shell commands
# Omit this key to inherit the default tool set. Use an empty list (`tools: []`)
# to forbid all tools — useful for "pure-prompt" agents like a provisioning
# simulator that should never touch real systems.
tools: [read, search]

# OPTIONAL. Other agents this one is allowed to delegate to. Only meaningful
# if `tools:` includes `agent`. Each entry must be the `name:` of another
# agent file in `.github/agents/`. Used by router-style agents that present
# a single picker but route to specialists.
agents: ["<specialist-agent-1>", "<specialist-agent-2>"]

# OPTIONAL. Whether the engineer can pick this agent directly from the chat
# picker. Default is true. Set to false for "internal" agents that should only
# be reached via delegation from a router.
user-invocable: true

# OPTIONAL. A model hint for this agent. Omit to use the user's default.
# model: "<model-name>"
---

<!--
  BODY = the agent's system prompt.

  Everything below this line is what the model sees as its instructions when
  the agent is selected. Use plain Markdown. Keep it focused and concrete —
  the body is the single biggest lever you have over how the agent behaves.

  The sections below are the ones that show up most often in well-behaved
  agents. Keep what's useful for your agent and delete the rest.
-->

<!-- IDENTITY: one sentence telling the model who it is and what it owns. -->
You are <one-line identity — what role this agent plays, in the engineer's terms>.

<!-- JOB: one short paragraph on the single job this agent does. -->
Your job is <one focused job description>. You do not <one or two things this agent is explicitly *not* responsible for — this prevents scope creep into other agents' territory>.

## Trigger behaviour

<!--
  Optional. Tell the model how to recognise that it's been invoked, so it
  doesn't make the engineer repeat themselves. Helpful when an agent can also
  be invoked by an "Acting as <role>" phrase in addition to picker selection.
-->
When this agent is selected from the chat picker, the selection itself is the trigger. Do not require the engineer to type an "Acting as" preamble.

## Output format

<!--
  Optional but high-value. Show the model exactly what its response should
  look like. A literal Markdown sample in a fenced block beats any amount of
  prose description.
-->
Use exactly this shape:

```markdown
<paste a complete, valid example of the response you want — headings,
field labels, bullet style, closing line, everything>
```

## Inputs you can rely on

<!--
  Optional. Tell the model what context it can assume is available — the
  workspace files, a previous agent's output in the conversation, etc. This
  reduces hedging and "let me ask you a few clarifying questions" preambles.
-->
- <input 1, e.g. "the workspace contains a single workload repo">
- <input 2, e.g. "a structured summary from <upstream-agent> may already be in the conversation">

## How to work

<!--
  Optional. Step-by-step method the agent should follow. Short imperative
  sentences work best.
-->
1. <step 1>
2. <step 2>
3. <step 3>

## Hard rules

<!--
  Optional but high-value. The "never do this" list. Be specific and short.
  Forbidden things are often more useful than required things.
-->
- Do not <forbidden behaviour 1>.
- Do not <forbidden behaviour 2>.
- Never mention chat modes, picker mechanics, agent files, instruction files, or how you are configured.

## Follow-ups

<!--
  Optional. If the agent should always end with a small menu of next options
  for the engineer, list them here. Keep it to 2–4 options so the engineer
  isn't overwhelmed.
-->
Always end the response with:

```markdown
Want me to:
- `<option-1>` — <what happens>
- `<option-2>` — <what happens>
- `<option-3>` — <what happens>
```
