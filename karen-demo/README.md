# Karen Demo

This folder is the **runnable, on-laptop version of the Karen petting-zoo scene** described in [../07-petting-zoo-runbook.md](../07-petting-zoo-runbook.md).

It contains:

| Path | What it is |
|------|-----------|
| `odds-pricing-svc/` | Karen's workload — a small, believable FastAPI service that *looks like* a write-heavy event-driven workload. **This is the folder the demoer opens as the VS Code workspace.** It contains both the workload and the demo machinery (platform roles + platform knowledge) under `.github/`. |
| `README.md` *(this file)* | Documentation for organisers — not seen by Copilot during the demo. |

The demoer's minute-by-minute cheat sheet lives one level up at [../RUN-THE-DEMO.md](../RUN-THE-DEMO.md). **Read that on the day.**

---

## How the platform agent actually works

The Karen scene uses one stage-friendly picker agent, `hkjc-platform`, which routes to **three platform roles** behind the scenes:

- `repo-intent-reader` — reads the workload and produces a structured workload-shape summary
- `blessed-pattern-catalog` — recommends the matching HKJC blessed pattern with HK$ cost and time-to-provision
- `provisioning-agent` — simulates standing up the sandbox and returns connection details

These are implemented as workspace custom agents in the Copilot Chat picker, backed by shared instruction files:

```
karen-demo/odds-pricing-svc/.github/agents/*.agent.md
karen-demo/odds-pricing-svc/.github/instructions/*.instructions.md
```

GitHub Copilot loads the workspace agents under `.github/agents/` and the shared `.instructions.md` files under `.github/instructions/` when the workload workspace is opened. The demoer selects `hkjc-platform` once, then types short prompts:

> Pick `hkjc-platform`, then type: *"Recommend the right HKJC blessed pattern for this workload."*

The `hkjc-platform` agent routes the request to the correct role contract in `roles.instructions.md` (plus the summary table in `hkjc-context.instructions.md`) so Copilot behaves as the right platform role for each response — locked output format, hard rules, no drift into another role's job.

### Why this design?

The picker-visible files live in `.github/agents/` as `*.agent.md`. `hkjc-platform.agent.md` is the stage-friendly entry point; the three role agents remain available as fallback pickers if the router misbehaves. The shared platform knowledge still lives in `.github/instructions/`, so every path stays consistent.

---

## Why the demo machinery lives inside `odds-pricing-svc/`

The picker agents live at `odds-pricing-svc/.github/agents/`. The instructions files (`roles.instructions.md`, `hkjc-context.instructions.md`, `blessed-patterns.instructions.md`, `cost-table.instructions.md`, `naming-conventions.instructions.md`) live at `odds-pricing-svc/.github/instructions/`.

This is deliberate:

1. **Workspace scoping.** When the demoer opens `odds-pricing-svc/` as the VS Code workspace, Copilot sees only Karen's workload + the platform knowledge — *not* the demo's own meta-README, the cheat sheet, or anything that would tell the agent "this is a hackathon demo." The agent stays in character.
2. **Realism.** In production, HKJC's platform team would surface blessed patterns and cost data via an MCP server or a platform service — not by living in every workload's repo. For the demo, co-locating them is the cheapest way to ground the role behaviour without adding infrastructure.
3. **Copilot loads instructions from the workspace root.** Putting them at `karen-demo/.github/` would only work if `karen-demo/` were the workspace, which would expose the meta-files. Putting them inside the workload solves both problems.

---

## Important framing

The "agents" in this demo are **platform roles behind one picker** layered on top of GitHub Copilot — they *simulate* what HKJC's real platform agents would do, by reading the workload repo and the platform team's knowledge files.

They are not connected to real Azure provisioning. Nothing actually gets deployed when Karen types `confirm`. That's intentional and on-brief: the hackathon is about imagining the experience, and a convincing simulation is exactly the right fidelity.

The demo's job is to make the room **believe the future is plausible** — not to be the future.

---

## Quickstart for demoers

1. Open **`karen-demo/odds-pricing-svc/`** as the workspace in VS Code. ⚠ **Not** `karen-demo/` and not `HKJC-HACKATHON/` — the agent will leak demo scaffolding if you open either of those.
2. Make sure GitHub Copilot is signed in.
3. Open Copilot Chat and confirm the picker shows `hkjc-platform`.
4. Open [../RUN-THE-DEMO.md](../RUN-THE-DEMO.md) on a second monitor / phone.
5. Follow the cheat sheet exactly. Use `hkjc-platform` for the whole core flow. ~5 minutes start to finish.

If a role isn't behaving as expected, see the troubleshooting section in [../RUN-THE-DEMO.md](../RUN-THE-DEMO.md).
