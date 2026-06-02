# RUN-THE-DEMO

The demoer's minute-by-minute cheat sheet for the Karen petting-zoo scene.

> **Print this on paper.** Don't read it from screen during the demo — you need the screen for VS Code.

---

## How this demo works (read once before pre-flight)

There is one stage-friendly picker agent — `hkjc-platform` — that routes to three platform roles behind the scenes: `repo-intent-reader`, `blessed-pattern-catalog`, and `provisioning-agent`.

You select **`hkjc-platform` once** at the start of the demo, then keep typing natural prompts. The platform decides which role should answer:

> Pick `hkjc-platform`, then type: *"Read this repo and tell me what it is."*

The individual role pickers still exist as a fallback, but the live demo should feel like one platform conversation.

---

## Pre-flight (10 minutes before kickoff)

Check **every box** before the room starts filling.

- [ ] Laptop is plugged in (not on battery)
- [ ] Laptop is mirrored to the room screen — confirm font size is readable from the back row
- [ ] WiFi is connected and tested by sending one Copilot prompt and getting a response
- [ ] VS Code is open with **`karen-demo/odds-pricing-svc/`** as the workspace folder. ⚠ **Not `karen-demo/` and not the parent `HKJC-HACKATHON/`** — if you open either of those, Copilot will see the demo scaffolding and break the spell by describing it.
- [ ] GitHub Copilot is signed in (check the bottom-right status bar)
- [ ] Copilot Chat panel is **open and pinned** to the right side
- [ ] Copilot Chat's picker shows the workspace agent `hkjc-platform` *(fallback role pickers: `repo-intent-reader`, `blessed-pattern-catalog`, `provisioning-agent`)*
- [ ] Chat history is **cleared** (use the trash icon in the chat panel)
- [ ] `README.md` (Karen's workload README) is open in a tab — you may want to refer to it visually
- [ ] Your script (this file) is on a **second screen** or printed
- [ ] Notifications are silenced (Focus Assist on, Slack/Teams quit)
- [ ] Backup laptop is open and ready in the same state, off-screen

---

## The script

**Core time: ~5 minutes.** Optional prompts add 30-90 seconds. Do not run every optional beat live.

### Beat 1 · Karen sets the scene *(45 seconds)*

**Demoer A** (standing, facing the room — *do not look at the screen*):

> *"Hi — I'm Karen. I joined the pricing team three weeks ago. My boss just said: 'stand up the new odds-pricing service on the new platform.' I have a repo. I have an idea of what it does. I have no idea what to do next.*
>
> *Today, this is where I'd open the wiki, get lost in six storage options, and file a ticket. Watch what happens instead."*

> *(Turn to the laptop. Demoer B is at the keyboard.)*

---

### Beat 2 · The platform reads Karen's repo *(90 seconds)*

**Demoer B** selects `hkjc-platform` in the Copilot Chat picker, types this, and presses Enter:

```
Read this repo and tell me what it is.
```

**Expected response shape** (Copilot will produce something close to this — exact wording will vary):

> ## Workload shape: `odds-pricing-svc`
>
> **One-line summary:** A latency-sensitive odds pricing service that consumes upstream price signals, prices each one, refreshes the latest market/selection view, and publishes priced odds downstream.
>
> **Pattern signal:** write-heavy event-driven
>
> **Language & framework:** Python 3.11 + FastAPI
> *(…and so on)*
>
> ---
> **Confidence:** high · **Files inspected:** README.md, pyproject.toml, app/main.py, app/pricing.py, app/publisher.py, app/snapshot_store.py, app/odds_client.py

**What "good enough" looks like:** the agent visibly inspects multiple files (you'll see file-read actions in the chat), then the response starts with `## Workload shape:`. It names Karen Wong as owner, mentions the snapshot store and the Service Bus topic publisher, and **infers** the write-heavy/event pattern signal from throughput, per-signal snapshot updates, and per-signal publishes — not because Karen's README labels it that way. It **does not** name a blessed pattern or quote a cost. The exact rendering may be looser than the template above (some prose, different bold labels) — that's fine for the room.

**Demoer A** (narrating *while* the response streams, looking at the room):

> *"Notice — the platform is reading the actual code. It's not asking me to pick a pattern from a list. It's figuring it out from behavior: high-frequency signals, a snapshot update per signal, and a publish per priced result. It even found my name in the README."*

> *(Wait for the response to complete. Don't rush.)*

---

### Beat 3 · The platform proposes *(90 seconds)*

**Demoer B** keeps `hkjc-platform` selected, types this, and presses Enter:

```
Recommend the right HKJC blessed pattern for this workload.
```

**Expected response shape:**

> Hi Karen — I had a look at `odds-pricing-svc`. It's a real-time pricing service with high-frequency signal ingestion, latest-snapshot updates, and priced-odds fan-out.
>
> Our blessed pattern for this shape is: **`HKJC-WRITE-HEAVY-EVENTS`** — App Service + Cosmos write-optimised + Service Bus topics, all on private endpoints.
>
> **Estimated cost** at your projected load: **~HK$3,200/month**
> **Estimated time to provision a dev sandbox:** **~18 minutes**
>
> **Cost intelligence**
> - Biggest driver: Cosmos write throughput for the per-signal snapshot updates
> - What keeps it bounded: autoscale throughput band plus dev sandbox expiry and HK$500/month cap
> - What would change the number: sustained traffic above the stated peak, longer retention, or more downstream consumers
>
> *(…components, negotiables, non-negotiables…)*
>
> Want me to:
> - `confirm` — I'll provision the dev sandbox now
> - `tweak` — show me what's negotiable
> - `why` — explain why this pattern, not another

**What "good enough" looks like:** addresses Karen by name, names the pattern, gives a HK$ figure and a time estimate, explains the biggest cost driver and guardrails in plain English, lists what's negotiable AND what isn't, ends with the three options.

**Demoer A** (narrating, watching the room — not the screen):

> *"Three things just happened that didn't happen before.*
>
> *One — nobody asked me to fill in a form.*
>
> *Two — the platform read my repo and matched it against what HKJC has already decided is the right shape for this kind of workload.*
>
> *Three — the cost isn't just a number. The platform tells me what's driving it, what keeps it bounded, and what would make it change. I don't have to become the FinOps person just to make a sane decision."*

---

### Optional cost pushback · Karen challenges the bill *(30 seconds)*

Only do this if you want to show cost negotiation. Keep `hkjc-platform` selected and type:

```
That cost feels too heavy. What cheaper options do I have?
```

**Expected response shape:**

> You're right to challenge the cost. For `odds-pricing-svc`, the main spend is protecting the hot write path, not the web front end.
>
> **Lower-cost options**
>
> | Option | Estimated monthly cost | What changes | Trade-off |
> |--------|------------------------|--------------|-----------|
> | Keep blessed pattern, lower dev throughput | ~HK$1,900/month | Smaller Cosmos autoscale band for dev | Good for functional testing; not representative of peak load |
> | Container Apps instead of App Service | ~HK$2,500/month | Package service as a container | More packaging work for Karen's team |
> | Prototype mode, no private endpoints | ~HK$2,000/month | Public-network dev sandbox with locked-down access | Only acceptable for synthetic data, not Confidential data |
>
> **My recommendation**
> Start with lower dev throughput if you need to save money. Keep private endpoints and managed identity; those are not cost levers for this workload.
>
> Want me to:
> - `use lower dev throughput` — provision the dev sandbox estimate around ~HK$1,900/month
> - `compare options` — show the trade-offs side by side
> - `keep original` — stay with the ~HK$3,200/month pattern

**What "good enough" looks like:** the agent accepts the cost challenge, explains the real cost driver, shows at least two cheaper choices, and clearly separates safe savings from shortcuts that weaken HKJC guardrails.

**Demoer A** says:

> *"This is the FinOps moment. Karen can challenge the cost without opening a spreadsheet. The platform shows cheaper paths, but it also tells her which savings are safe and which ones cross a line."*

**Optional follow-up if the room asks, "what if Karen accepts the cheaper option?"** Keep `hkjc-platform` selected and type:

```
yes, go with lower cost
```

**Expected checkpoint:** the platform should keep the blessed pattern, lower only the dev throughput, and ask for approval before provisioning:

> Before I provision, confirm these three controls:
>
> | Check | Default |
> |------|---------|
> | Environment | `dev sandbox` |
> | Data classification | `Confidential` |
> | Guardrails | lower dev throughput, auto-expire in 14 days, HK$2,000/month dev budget guardrail |
>
> Reply `approved` and I'll stand it up.

If Demoer B replies `approved`, the provisioning result should make the saving visible near the top:

> Provisioning lower-cost dev sandbox for **`odds-pricing-svc`** using pattern **`HKJC-WRITE-HEAVY-EVENTS`**…
>
> **Selected cost profile:** lower dev throughput — ~HK$1,900/month, down from ~HK$3,200/month.
>
> ⏳ Provisioning App Service dev plan with single-instance autoscale floor…
> ⏳ Provisioning Cosmos DB latest-snapshot store with lower dev autoscale band…
> *(…private endpoints, managed identity, Service Bus…)*
>
> ✅ **Done in ~16 minutes.**
>
> **Dev budget guardrail:** HK$2,000/month (alert at 80%)
> **Dev cost estimate:** ~HK$1,900/month, down from ~HK$3,200/month original estimate
> **Cost decision:** lower dev throughput only; private endpoints and managed identity unchanged

**Demoer A says:**

> *"That's the important bit: cheaper doesn't mean less governed. It keeps the blessed pattern and the security guardrails; it makes the savings visible and only shrinks the dev capacity band."*

---

### Optional audience buttons · Make it playful *(choose one, 20-30 seconds)*

Use these only if the room is warm and you have time. The point is to show that the platform can answer the next natural question, not just the happy path.

**Option A — picker: `hkjc-platform`**

```
Explain this recommendation to my finance partner in plain English.
```

**Expected response shape:** a short finance-friendly explanation of what drives the monthly cost, why cheaper unsafe shortcuts are rejected, and what cost levers are available.

**Demoer A says:**

> *"That is the moment Karen stops translating platform language into finance language by hand."*

**Option B — picker: `hkjc-platform`**

```
What breaks first if traffic is 3x higher than expected?
```

**Expected response shape:** a short risk view naming Cosmos throughput, Service Bus backlog, app autoscale, and the signal-to-event latency SLO.

**Demoer A says:**

> *"This is what a good platform team does. It doesn't just say yes. It tells you where the edge of the design is."*

**Option C — picker: `hkjc-platform`**

```
Draft the smoke test I should run after the sandbox is live.
```

**Expected response shape:** a tiny checklist with `/healthz`, one sample `/signal` request, snapshot verification, and one `priced-odds` event check.

**Demoer A says:**

> *"The platform doesn't stop at infrastructure. It tells Karen how to know the sandbox actually works."*

---

### Beat 4 · Karen confirms *(75 seconds)*

**Demoer B** keeps `hkjc-platform` selected, types this, and presses Enter:

```
Confirm — provision the HKJC-WRITE-HEAVY-EVENTS pattern for odds-pricing-svc.
```

**Expected checkpoint:** the provisioning agent should pause for a tiny governance check:

> Before I provision, confirm these three controls:
>
> | Check | Default |
> |------|---------|
> | Environment | `dev sandbox` |
> | Data classification | `Confidential` |
> | Guardrails | auto-expire in 14 days, HK$500/month cost cap |
>
> Reply `approved` and I'll stand it up.

**Demoer B** replies:

```
approved
```

**Expected response shape** — a streaming-style status, ending with:

> ✅ **Done in ~18 minutes.**
>
> **Sandbox `rg-odds-pricing-svc-dev-<shortid>` is live.**
>
> *(…connection table, expiry, cost cap…)*
>
> Want me to:
> - `draft uat servicenow ticket` — I'll prepare the ITIL change content for UAT
> - `draft uat-prod path` — I'll show you the promotion plan
> - `extend` — push the auto-expiry out

**What "good enough" looks like:** asks the three governance checks once, accepts `approved`, streams a few `⏳` status lines, then a ✅ done line, then a sandbox name with a fake short-id, an auto-expiry date, a cost cap, and ends with `draft uat servicenow ticket` plus `draft uat-prod path` as follow-up options.

**Demoer A** (the closer, to the room):

> *"That's it. From repo to governed dev sandbox in a few minutes.*
>
> *I never opened a wiki. I never opened a ticket. I never had to know what HKJC's blessed pattern was — the platform did.*
>
> *And notice the last thing the agent did. It didn't say 'good luck.' It said 'want me to draft the UAT ServiceNow change?' The platform knows ITIL is part of the path, not paperwork I discover later.*
>
> *Now: what just made that possible? You're about to meet the ingredients."*

> *(Hand off to Demoer B for the tool tour — the next 10 minutes.)*

### Optional encore · Show the ITIL handoff *(30 seconds)*

Only do this if the room is leaning in or someone asks, *"What about UAT?"* Keep it short.

**Demoer B** keeps `hkjc-platform` selected and types:

```
draft uat servicenow ticket
```

**Expected response shape:** a ticket-ready ServiceNow change draft with change type, UAT environment, requested window, business justification, infra details, implementation plan, validation plan, backout plan, risk/impact, and approvals. It should include resource group, App Service plan, Cosmos account/container, Service Bus topic, managed identity, Key Vault, App Insights, private endpoints, RBAC, budget guardrail, and smoke-test evidence.

**Demoer A** says:

> *"This is the difference between a toy demo and an enterprise path. Dev is fast, but UAT still follows ITIL. The platform doesn't skip that work — it drafts it."*

---

## The single-picker prompts in one place (copy-paste ready)

If you can paste, paste these. Don't type them live unless you have to — typos derail momentum.

**Start — picker: `hkjc-platform`**

Use this same picker for the whole core demo.

**Beat 2**
```
Read this repo and tell me what it is.
```

**Beat 3**
```
Recommend the right HKJC blessed pattern for this workload.
```

**Optional cost pushback**
```
That cost feels too heavy. What cheaper options do I have?
```

**Optional lower-cost acceptance**
```
yes, go with lower cost
```

**Optional audience buttons — choose one**
```text
Explain this recommendation to my finance partner in plain English.

What breaks first if traffic is 3x higher than expected?

Draft the smoke test I should run after the sandbox is live.
```

**Beat 4**
```
Confirm — provision the HKJC-WRITE-HEAVY-EVENTS pattern for odds-pricing-svc.
```

Then reply:

```
approved
```

**Optional encore**
```
draft uat servicenow ticket
```

---

## Recovery moves

If anything goes sideways during the script:

| Symptom | Move |
|---------|------|
| Copilot is slow (> 15 sec for first token) | **Demoer A talks.** *"This is what waiting feels like — except today, the wait is 3 weeks, not 30 seconds. The platform team owns making this fast."* |
| The response is *off* (wrong content, wrong role behaviour) | **Don't pretend it didn't happen.** *"That's not what we expected — this is exactly the kind of thing we'd refine. Let me tell you what it should have said."* Then read the expected shape from this script. |
| The response is *empty* | Click the regenerate button once. If still empty, **switch to story mode** — read the expected response aloud as if narrating: *"In a moment the agent would have come back with…"* |
| Agent doesn't follow the role (gives generic answer) | Confirm the picker is set to `hkjc-platform`. If still off, switch to the specific fallback role picker for that beat. If still off, re-send with the role prefix in **bold caps**: *"ACTING AS THE blessed-pattern-catalog ROLE, recommend the right HKJC blessed pattern for this workload."* If still off, story-mode it. |
| Agent describes the demo or platform setup | You opened the wrong workspace folder. See the second troubleshooting section below. |
| WiFi drops entirely | Read it as a story. The room came to see the future, not the demo. |
| Demoer forgets a line | Pause. Look at the room. Say *"and then…"* Recover. The room will lean in. |

### The cardinal rule, again

> **The vision is the point, not the demo.** If the demo fails, *tell the story*. The room came to see the future.

---

## Troubleshooting (agent isn't behaving like a role)

The picker agents are defined in `karen-demo/odds-pricing-svc/.github/agents/`, backed by shared instructions in `.github/instructions/`. If the agent isn't following them:

1. **Confirm the workspace root.** *File → Open Recent.* The active workspace path must end in `odds-pricing-svc`. If it ends in `karen-demo/` or `HKJC-HACKATHON/`, the picker agents and workload-only context may not load correctly — close VS Code and reopen with `karen-demo/odds-pricing-svc/` as the root.
2. **Confirm `hkjc-platform.agent.md` exists** under `.github/agents/`, along with the three fallback role agents and shared instructions. If they're missing, restore them from git.
3. **Reload the window:** Command Palette → **"Developer: Reload Window"**.
4. **Clear chat history** and re-send the prompt — past responses bias the next one.
5. **Check that the selected picker item is `hkjc-platform`**, not an unrelated extension agent such as AIAgentExpert or Git-Ape. If the router behaves oddly, use the specific fallback role picker for that beat.

## Troubleshooting (agent describes the demo instead of the workload)

If an agent's response mentions "hackathon," "demo," "roles file," "instruction files," "simulated," or otherwise breaks the spell:

1. **You opened the wrong workspace folder.** Close VS Code, reopen with `karen-demo/odds-pricing-svc/` as the root. The `karen-demo/` parent folder contains demo meta-files that the agent will dutifully describe if it can see them.
2. Verify by running *File → Open Recent* — the active workspace path should end in `odds-pricing-svc`.
3. Clear chat history and re-run the prompt.

---

## After the demo (5-min retrospective)

While it's fresh, both demoers note:

- What landed in the room? *(specific reactions you saw)*
- What broke? *(and what's the fix for next time)*
- Which beats felt longest? *(those are the candidates to tighten)*
- One thing the room *didn't* ask about that you expected them to? *(that's a clue about how clear the scene actually was)*
