# 04 — Idea Sparks

> **These are not solutions. They are starting points.** Use them to prime imagination, not to copy. The judges will reward originality. The best teams will use these as a springboard to somewhere we haven't thought of yet.

Each spark follows the same shape:
- **The frustration today** — what Karen lives through now
- **The "step ahead" moment** — what the platform notices, proposes, or does
- **What composes it** — the kinds of Copilot agents / skills / MCP tools that make it real
- **Why it's a "step ahead" idea, not a portal**

---

## Spark 1 · Onboard-by-Intent

**The frustration today**
Karen joins a new team. She's told to "stand up the new pricing service on the platform." She spends the first three days reading wiki pages, decoding which of six storage options is right, and pinging two people on the platform team to confirm she got the network shape right.

**The "step ahead" moment**
Karen pushes her first commit. A Copilot agent reads her repo, recognises the shape (a write-heavy event-driven service), and opens a chat:
> *"Looks like a high-throughput pricing service. The HKJC blessed pattern for this is: Service Bus + Cosmos + private endpoint to the odds API. Estimated cost: ~$420/month. Confirm and I'll provision a sandbox today, or tell me what to change."*
Karen types `confirm`. The platform does the rest.

**What composes it**
- A **repo-aware analysis skill** (reads code shape, dependencies, traffic patterns)
- A **blessed-pattern catalog agent** (knows what HKJC's gold paths look like)
- A **provisioning agent** (turns the confirmed plan into IaC and applies it)

**Why it's "step ahead"**
The platform proposed before Karen asked. She never read a wiki. She never opened a ticket. Her first interaction with the platform team was a `confirm`.

---

## Spark 2 · Pre-Flight for Endpoint Access

**The frustration today**
Karen needs her service to call the internal odds API. She files a firewall request. Three days later, security comes back asking for the source CIDR, the auth model, and which environments. She doesn't know. She asks the platform team. They ask her. The loop costs a week.

**The "step ahead" moment**
Karen adds a line of code: `odds_client = OddsAPI()`. A Copilot agent recognises the call, inspects her workload's identity and network shape, and pre-fills the access request in the chat:
> *"You're calling the odds API from `pricing-svc`. I've drafted the access request: source = pricing-svc managed identity, scope = read-only, environments = dev → uat → prod. Security needs to approve prod. Confirm to send dev + uat now?"*
Karen has access in dev within 15 minutes. Prod is auto-routed to the right approver with all context attached.

**What composes it**
- A **code-intent detector** (sees the import / the call)
- A **policy-aware drafting skill** (knows the access request format and what security needs)
- An **approval routing agent** (knows who approves what)

**Why it's "step ahead"**
Karen never had to know what a CIDR is. The platform translated her *intent* into the security team's language.

---

## Spark 3 · PoC-in-an-Hour

**The frustration today**
Karen wants to test an idea — *"would Cosmos work better than Postgres for this?"* — and the answer is: open a project, write a justification, get budget approval, wait for provisioning. By the time she has an environment, she's lost the thread.

**The "step ahead" moment**
Karen says in chat: *"I want to try this with Cosmos for a day."* A Copilot agent stands up a sandboxed lane with auto-expiry in 48 hours, no ticket, no budget conversation, capped at $50.
> *"Sandbox `karen-poc-cosmos-7f3a` is live. Expires Friday 6pm. Budget cap: $50. Here's your connection string and a one-click teardown."*

**What composes it**
- A **sandbox provisioning agent** (with hard cost & time caps baked in)
- A **policy guardrail skill** (knows what's allowed in PoC scope)
- An **auto-teardown scheduler**

**Why it's "step ahead"**
The platform said *yes* by default, with safety rails — instead of saying *"file a ticket"* by default. Speed is the experience.

---

## Spark 4 · The Blessed Path Concierge

**The frustration today**
Karen Googles *"how to do retries with backoff in our stack"* and gets a Stack Overflow answer that's wrong for HKJC's environment. She copies it anyway. Three months later, an incident traces back to it.

**The "step ahead" moment**
Karen asks Copilot the same question — but Copilot has the **HKJC blessed-pattern skill** loaded. The answer comes back grounded in HKJC's actual library, with a link to the internal example, and a one-line *"this is the blessed pattern as of last Tuesday."*

**What composes it**
- A **blessed-pattern knowledge skill** (curated, owned by the platform team, refreshed weekly)
- An **MCP tool** that surfaces the actual internal code samples
- A **deprecation-watch skill** (warns when a pattern she's already using has been superseded)

**Why it's "step ahead"**
The platform showed up *inside her IDE*, in the moment of the question — not in a wiki she'd have to remember to check.

---

## Spark 5 · The Cost Whisperer

**The frustration today**
Karen designs a service. It ships. Two months later, finance forwards a bill and asks why the new pricing service is costing $4k/month. She doesn't know what's expensive. Nobody told her at design time.

**The "step ahead" moment**
While Karen is still designing — before any code is provisioned — a Copilot agent watches the shape of her plan and whispers:
> *"Heads up: the way you've shaped this with premium Cosmos + cross-region replication will land at ~$3,800/month at your projected load. Here's a shape that meets your stated SLO at ~$1,100/month. Want me to draft the diff?"*

**What composes it**
- A **design-aware cost estimation skill**
- A **pattern alternative agent** (knows cheaper shapes that meet the same SLO)
- A **diff drafter** (rewrites her IaC if she says yes)

**Why it's "step ahead"**
The platform brought finance into the design conversation **before** the bill, not after. Karen learned without being lectured.

---

## Spark 6 · Pager Co-pilot

**The frustration today**
3 AM. The pager goes off. Karen opens her laptop. She has to figure out: what changed today, what does the runbook say, who else is awake, and where do the dashboards live. She loses the first 20 minutes to orientation.

**The "step ahead" moment**
The pager fires. By the time Karen opens her laptop, a Copilot agent has already posted in the incident channel:
> *"Pricing service p99 latency spiked at 02:47. Top 3 likely causes based on the last 24h of changes: (1) deploy at 22:15 changed connection pool config — diff attached, (2) odds API saw a 3x request spike, (3) Cosmos throttled 14 times. Runbook section 4.2 applies. @on-call-secondary is also paged."*

**What composes it**
- A **change-correlation agent** (links the symptom to recent deploys)
- A **runbook-aware skill** (finds the right section automatically)
- An **incident-triage agent** (pages the right people, posts context)

**Why it's "step ahead"**
The platform did the first 20 minutes of orientation work *before Karen woke up*.

---

## Spark 7 · The Upgrade Crystal Ball

**The frustration today**
The platform team announces: "we're upgrading the runtime in 6 weeks." Karen has 11 services. She has no idea which ones break. She procrastinates. Week 5, she panics.

**The "step ahead" moment**
The day the upgrade is announced, every workload owner gets a personalised report from a Copilot agent:
> *"For your 11 services: 8 are clean, 2 will need a config change (PR drafted, review here), 1 uses a deprecated API and will need a rewrite (suggested approach attached). Estimated total effort: 4 hours of your time. Want me to open the PRs for the 2 simple ones now?"*

**What composes it**
- A **dependency-scanning skill**
- A **change-impact agent** (simulates the upgrade against each workload)
- A **PR-drafting agent** (does the trivial fixes itself)

**Why it's "step ahead"**
Karen didn't have to read the upgrade notes. The platform read them *for* her, *about* her code.

---

## Spark 8 · Compliance Drift Sentinel

**The frustration today**
A compliance policy changes. An email goes out. 200 workload owners are now expected to update their IaC. 60% never see the email. Audit catches it months later.

**The "step ahead" moment**
The policy change happens. Within an hour, a Copilot agent scans every workload, finds the 73 that drift, and opens a draft PR against each one with the fix and a one-paragraph explanation:
> *"This PR brings `pricing-svc` in line with the updated data-residency policy effective Aug 1. Change: storage account region pinned to HK. No code impact. Merge by Jul 25."*

**What composes it**
- A **policy-watch skill** (knows when policies change)
- A **workload-scanning agent** (finds drift across the estate)
- A **PR-drafting agent** with a **plain-English explainer skill**

**Why it's "step ahead"**
Compliance stopped being an email Karen ignored. It became a PR she could review in 30 seconds.

---

## How to use these in a 5-minute pitch

Don't pitch one of these as-is. Use them as **provocations**:

- *"Our spark was Onboard-by-Intent, but we asked: what if the platform also remembered the last 5 services Karen built and predicted the 6th before she even started?"*
- *"We saw Pager Co-pilot, but we wondered: what if the platform paged Karen **less** by fixing the obvious stuff itself?"*

The teams that **stretch a spark into something new** will out-pitch the teams that copy one verbatim.
