# 07 — Petting Zoo Runbook

> **The most important 25 minutes of the day.** This is the only moment where teams *see* the toolkit in motion. If this slot lands, ideation flies. If it bombs, teams pitch portals.

**Owner:** Platform team demoer (1 lead + 1 backup operating the laptop)
**Slot:** 25 minutes, immediately after kickoff
**Format:** Karen scenario (5 min) → Tool tour (10 min) → Open zoo (10 min)

---

## What we're optimising for

1. **Belief** — teams leave thinking *"these tools are real and this future is plausible"*
2. **Composition literacy** — teams see how 2–3 agents *work together*, not just what each one does alone
3. **Imagination headroom** — we deliberately leave the obvious use cases unshown, so teams have somewhere to go

What we are **not** optimising for: completeness, polish, or teaching the toolkit deeply. Teams have catalog cards ([06-agent-skill-catalog-template.md](06-agent-skill-catalog-template.md)) for reference.

---

## Block 1 · The Karen scenario *(5 min)*

A scripted live demo. One platform team member role-plays Karen out loud. Another drives Copilot. The audience watches the platform anticipate.

> 🎙️ **The runnable version of this scene lives in [karen-demo/](karen-demo/).** It contains the sample workload (`odds-pricing-svc/`), three GitHub Copilot custom chat modes that play the agents, and the platform team's blessed-pattern + cost knowledge files. The demoer's minute-by-minute cheat sheet is [karen-demo/RUN-THE-DEMO.md](karen-demo/RUN-THE-DEMO.md).

### Why open with this

Telling teams *"the platform thinks ahead"* is words. Showing them Karen's frustration evaporate in 4 minutes is a memory. Every team will measure their own pitch against this scene.

### Script template *(adapt to HKJC's real tools)*

> The script below uses the example tools from [06-agent-skill-catalog-template.md](06-agent-skill-catalog-template.md) (Repo Intent Reader, Blessed Pattern Catalog, Provisioning Agent). **Replace with HKJC's actual agents/skills.** Aim for ~250 words spoken; the rest is what's happening on screen.
>
> A **fully-prepared, runnable version** of this script — with the agents already implemented as Copilot chat modes — is in [karen-demo/RUN-THE-DEMO.md](karen-demo/RUN-THE-DEMO.md). Use that on the day. The script below is the *narrative version* for understanding the structure.

---

**[SCENE: laptop screen mirrored to the room. VS Code is open with a small Python repo. Demoer A is standing, plays Karen. Demoer B is at the keyboard.]**

**A (as Karen, to the room):**
> *"Hi — I'm Karen. I joined the pricing team three weeks ago. My boss just said: 'stand up the new odds-pricing service on the new platform.' I have a repo. I have an idea of what it does. I have no idea what to do next. Today, this is where I'd open the wiki, get lost in six storage options, and file a ticket. Watch what happens instead."*

**A:** *(turns to laptop, types one commit message and pushes)*

**[ON SCREEN: Copilot chat opens automatically. An agent posts:]**

> *"Hi Karen — I had a look at `odds-pricing-svc`. It looks like a write-heavy event-driven service: FastAPI, you're publishing to a queue on every price update, and you're calling the internal odds API.*
>
> *Our blessed pattern for this shape is: **Service Bus + Cosmos (write-optimised) + private endpoint to the odds API.** Estimated cost at your projected load: **~HK$3,200/month**. Estimated time to provision: **18 minutes**.*
>
> *Want me to:*
> - *`confirm` — provision the dev sandbox now*
> - *`tweak` — show me what's negotiable*
> - *`why` — explain why this pattern, not another"*

**A (as Karen, narrating):**
> *"Three things just happened that didn't happen before. One — nobody asked me to fill in a form. Two — the platform read my repo and figured out what I was building. Three — I didn't have to know what 'write-optimised' means. I just have to confirm."*

**A:** *(types `confirm`)*

**[ON SCREEN: provisioning agent posts a streaming status. ~30 seconds of real or simulated output. Ends with:]**

> *"Done. Sandbox `odds-pricing-svc-dev` is live. Connection details posted to your team's chat. Expires in 14 days unless you promote. Want me to draft the uat → prod path now, or come back to it?"*

**A (closing the scene, to the room):**
> *"That's it. From push to provisioned in under 4 minutes. I never opened a wiki. I never opened a ticket. I never had to know what HKJC's blessed pattern was — the platform did.*
>
> *Now: what just made that possible? You're about to meet the ingredients."*

**[Hand off to Block 2.]**

### What makes this scene work

- **Karen speaks like a human, not a slide.** She narrates her frustration, not her requirements.
- **The platform initiates** every move except `confirm`. Karen never fills in a form.
- **The agent shows reasoning** ("write-heavy event-driven service") so the audience sees the *thinking*, not just the doing.
- **The cost is named upfront.** Money is the ultimate "step ahead."
- **The agent asks one good follow-up question at the end** ("draft the uat → prod path now?"). That models composition.

### What to leave out

- **Don't show every tool in the toolkit** — only the 3 that drive this scene. Save the rest for Block 2.
- **Don't explain the architecture** — Karen doesn't, so neither do you.
- **Don't apologise for things that don't work** — if a tool can't do something live, *say what it would do* and move on. Don't break the scene.

---

## Block 2 · The tool tour *(10 min)*

60 seconds per item, 6–10 items. Same script for every item. Speed matters.

### The 60-second tool script

For each item in the catalog, say only:

1. **What it is, in one sentence.** *("This is the Repo Intent Reader — it summarises what a workload is actually doing.")*
2. **What it took in, in the Karen scene.** *("It took Karen's repo.")*
3. **What it gave back.** *("It gave back: 'write-heavy event-driven service.' That summary is what the next agent reasoned over.")*
4. **One thing it can do that we didn't show.** *("It can also notice when Karen's repo *changes* shape — for example if she adds a database call, it'll re-summarise.")*

That's 60 seconds. Move on.

### Order matters

Demo the tools **in the order they appeared in the Karen scene**, then the ones that didn't appear. This reinforces the composition pattern.

### What demoers must resist

- ❌ Going deep on any one tool ("let me show you all the options…")
- ❌ Showing the dashboard / admin UI of any tool (we don't want teams pitching dashboards)
- ❌ Explaining the implementation ("under the hood it uses…")
- ✅ Saying *"and that's it"* and moving on

### Closing the tour *(last 60 seconds)*

> *"That's the toolkit. Six things. Notice we didn't show you a portal. We didn't show you a ticket queue. The Karen demo used three of these together. Your job in the next 90 minutes is to compose your own scene — using these ingredients, for a frustration you've actually seen."*

---

## Block 3 · The open zoo *(10 min)*

Teams have laptops open. They poke. We answer questions. **They are not building anything.**

### Setup

- Each team has **one laptop minimum** with Copilot signed in and all agents/skills pre-loaded
- Coaches float — *one per 2 teams*
- Catalog cards on the table

### What teams should do

- Try invoking 2–3 agents themselves, just to see them respond
- Look at what each one returns
- Start whispering about which ones might compose into something interesting

### What coaches do

- **Answer "what does this do?"** — point to the catalog card and let them read
- **Answer "can it also do X?"** — say *"probably not, but pretend it can for the pitch — then we'll know to build it"*
- **Redirect "we're trying to build a working version of…"** — *"Save it for the pitch. Right now you're just getting a feel for the ingredients."*
- **Spot the team that's silent** — go sit with them and ask *"who's the most frustrated engineer you know?"*

### Hard stop at 10 min

MC calls time. Laptops close (or move to the side). Worksheets come out. Ideation begins.

---

## Pre-event prep timeline

### T-7 days

- [ ] Catalog finalised ([06-agent-skill-catalog-template.md](06-agent-skill-catalog-template.md)) — 6–10 items, plain English
- [ ] Karen scenario script adapted to HKJC's real tools
- [ ] Demo laptops identified — one per team + one for the demoer + one spare
- [ ] Demoer A (Karen) and Demoer B (driver) named
- [ ] Backup demoer named (in case A or B can't make it)

### T-3 days · Dry run

- [ ] Full dress rehearsal of the Karen scene end-to-end
- [ ] Time it — must be ≤ 5 minutes including Karen's narration
- [ ] Test on the actual demo laptop, on the actual network, projected to a screen
- [ ] Tool tour rehearsal — every item gets its 60 seconds, no more
- [ ] Identify the 1–2 things most likely to break live (auth tokens, slow responses, network)

### T-1 day · Pre-flight

- [ ] All laptops imaged with Copilot + agents/skills + the Karen demo repo pre-cloned
- [ ] All laptops signed into Copilot with valid sessions (sessions don't expire overnight)
- [ ] Test the projector/screen mirror with the actual demo laptop
- [ ] WiFi tested with all laptops simultaneously (it'll be the bottleneck)
- [ ] Catalog cards printed (one per participant + 5 spares)
- [ ] Worksheets printed on A3
- [ ] Karen scenario script printed, in front of demoers

### T-2 hours · Same-day

- [ ] Demoers do one final run-through in the actual room
- [ ] All laptops opened, Copilot pinged once to wake auth
- [ ] One laptop reserved as the **screen** for the Karen demo (stays untouched)
- [ ] Backup plan reviewed (see below)

---

## Failure recovery plays

Live demos break. Have these in your back pocket. Practice them.

| If this happens during the Karen scene | Do this |
|----------------------------------------|---------|
| Copilot is slow to respond | Karen narrates her frustration *to the room* while waiting. *"This is what waiting feels like — except today, the wait is 3 weeks."* Buys you 30s of cover. |
| An agent returns the wrong thing | Don't pretend it didn't. Say *"that's not what we expected — this is exactly the kind of thing we'd refine. Let me tell you what we'd want it to say."* Then read the script. |
| The demo laptop dies entirely | Switch to the backup laptop (kept open and signed in). If both die, **read the script as a story** — *"imagine Karen is here. She pushes a commit. The agent says…"* This still works. |
| WiFi drops | Same as above. The story still lands. The point is *what the platform should feel like*, not the technology. |
| You forget your line | Say *"and then…"* and pause. The room will lean in. Recover. |

### The cardinal rule

> **The vision is the point, not the demo.** If the demo fails, *tell the story*. The room came to see the future, not the prototype.

---

## After the day · Demo retrospective

5 minutes with the demoers, while it's fresh:

- What landed? What did the room react to?
- What broke? What's the fix for next time?
- Which tools did teams actually compose into their pitches? (That's your real signal of which catalog cards worked.)
- Which tools did *no* team use? (Either the card was bad, or the tool isn't useful — investigate.)

This retrospective is more valuable than the pitches themselves for the platform team's roadmap.
