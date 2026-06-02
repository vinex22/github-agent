# 06 — Copilot Agent & Skill Catalog Template

> **For the platform team to fill in 1–2 weeks before the hackathon.** This catalog is what teams receive at the start of the day during the "petting zoo" segment. Print one copy per participant.
>
> The catalog is **deliberately short**. Teams will compose richer experiences from a smaller, well-described toolkit than from a sprawling list. **Aim for 6–10 items total.**

---

## How to write a good catalog card

Each card should answer four questions in plain English:

1. **What does it do** — one sentence, no jargon
2. **What does it take in** — what triggers it / what it needs to know
3. **What does it give back** — what the engineer or another agent gets
4. **What does it compose well with** — point to other entries in this catalog

> 🎯 **The test:** if a non-engineer can read the card and say *"oh, I can imagine using that in a story"*, it's good. If they need a follow-up question, rewrite it.

---

## Catalog template (copy-paste per item)

```markdown
### [Name of agent / chat mode / skill / MCP tool]

**Type:** ☐ Custom chat mode &nbsp; ☐ Skill &nbsp; ☐ MCP tool &nbsp; ☐ Agent &nbsp; ☐ Other: ________

**What it does (1 sentence)**
___________________________________________________________________

**What it takes in**
- Input 1: __________________
- Input 2: __________________

**What it gives back**
- Output 1: __________________
- Output 2: __________________

**Composes well with**
- [other catalog item] — because __________________
- [other catalog item] — because __________________

**Example invocation in plain English**
> *"When Karen does X, this agent does Y and hands Z to the next agent."*

**What it cannot do** *(set expectations early)*
- __________________
- __________________
```

---

## Example catalog cards (illustrative only — replace with HKJC's actuals)

These are **examples to show the shape** of a good card. Replace them entirely with the real Copilot agents/skills HKJC will provide.

### Repo Intent Reader *(example)*

**Type:** Skill

**What it does (1 sentence)**
Reads a workload's repo and infers the *shape* of the service — language, frameworks, traffic pattern, dependencies.

**What it takes in**
- A repo URL or local path
- Optional: a hint about workload type

**What it gives back**
- A structured summary: *"Python FastAPI service, write-heavy, depends on Cosmos and Service Bus, calls 2 internal APIs"*

**Composes well with**
- *Blessed Pattern Catalog* — because the shape can be matched to a known good pattern
- *Cost Estimator* — because cost depends on shape

**Example invocation in plain English**
> *"When Karen pushes her first commit, this skill summarises what she's actually building so other agents can reason about it."*

**What it cannot do**
- It does not write code
- It does not provision anything

---

### Blessed Pattern Catalog *(example)*

**Type:** Skill (knowledge)

**What it does (1 sentence)**
Knows HKJC's gold-path architectures for common workload shapes and can recommend one given a repo summary.

**What it takes in**
- A workload shape summary

**What it gives back**
- A named pattern + a one-paragraph "why this fits"
- A link to the IaC template
- Notes on what's negotiable and what isn't

**Composes well with**
- *Repo Intent Reader* — feeds it the shape
- *Provisioning Agent* — hands off the chosen pattern to provision

---

### Provisioning Agent *(example)*

**Type:** Agent

**What it does (1 sentence)**
Takes a confirmed pattern + a workload name and provisions the resources via IaC, with cost & policy guardrails baked in.

**What it takes in**
- A pattern name
- A workload identity
- Environment (dev / uat / prod)

**What it gives back**
- Provisioned resources + connection details
- A summary post in the workload's chat channel

**Composes well with**
- *Blessed Pattern Catalog* — receives the chosen pattern
- *Cost Estimator* — defers if cost exceeds threshold

**What it cannot do**
- Cannot provision unblessed patterns without explicit override
- Cannot touch prod without an approval

---

## Catalog completeness checklist *(for the platform team)*

Before printing for the hackathon, confirm:

- [ ] Catalog is **6–10 items** (not 30)
- [ ] Every item is described in plain English
- [ ] Every item has at least one "composes well with" link to another item
- [ ] At least one item is a **knowledge skill** (catalog, pattern, runbook)
- [ ] At least one item is an **action agent** (does something, not just informs)
- [ ] At least one item is an **observation skill** (notices something — a code change, a metric, a policy)
- [ ] Every item has a "what it cannot do" — sets honest expectations
- [ ] A non-engineer was given the catalog and could imagine a story using it

> ⚠ **If teams pitch experiences that need agents not in the catalog, that is a *good* sign**, not a bad one. Capture those gaps — they become next quarter's roadmap.

---

## Tips for the petting zoo demo

The petting zoo has its own runbook: [07-petting-zoo-runbook.md](07-petting-zoo-runbook.md). Headlines:

- The catalog you build here **is what the demo references**. The Karen scenario uses 3 of these items end-to-end. The tool tour gives every item its 60 seconds.
- Pick **3 items** from this catalog that compose into the Karen scene. Mark them clearly — those three carry the demo.
- **Don't suggest specific use cases.** That's what the teams are here to invent.
