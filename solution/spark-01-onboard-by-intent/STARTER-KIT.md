# Starter Kit: Onboard-by-Intent

## Demo promise

"Karen opens a repo, asks what platform pattern it needs, challenges the cost, and gets a governed sandbox plus UAT ticket without reading a wiki."

## Minimum demo to build

Build a VS Code Copilot-style chat flow with four turns:

1. Read repo and summarize workload shape.
2. Recommend the HKJC blessed pattern.
3. Handle cost pushback with lower-cost options.
4. Provision a lower-cost dev sandbox and draft a ServiceNow UAT ticket.

## Suggested files to create

```text
.github/agents/platform-onboarding.agent.md
.github/instructions/platform-patterns.instructions.md
.github/instructions/cost-table.instructions.md
mock-workload/README.md
mock-workload/app/main.py
mock-workload/app/publisher.py
mock-workload/app/snapshot_store.py
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Repo intent reader | Reads code and describes workload shape only |
| Pattern catalog | Maps shape to blessed pattern and cost |
| Provisioning agent | Produces governed sandbox output and ITIL handoff |

## Sample prompts

```text
Read this repo and tell me what it is.
```

```text
Recommend the right HKJC blessed pattern for this workload.
```

```text
That cost feels too heavy. What cheaper options do I have?
```

```text
use lower dev throughput
```

```text
approved
```

```text
draft uat servicenow ticket
```

## Mock workload signals

Use these signals so the repo reader can infer the pattern:

- FastAPI endpoint `POST /signal`.
- Cosmos latest-snapshot write on every accepted signal.
- Service Bus topic publish on every priced result.
- `DefaultAzureCredential` for managed identity.
- README states owner, throughput, latency, and data classification.

## Expected output anchors

The demo is working if the assistant says:

- `## Workload shape: odds-pricing-svc`
- `Pattern signal: write-heavy event-driven`
- `HKJC-WRITE-HEAVY-EVENTS`
- `~HK$3,200/month`
- `lower dev throughput - ~HK$1,900/month`
- `private endpoints and managed identity unchanged`
- `ServiceNow change draft`

## Stub integration contract

```json
{
  "workload": "odds-pricing-svc",
  "owner": "Karen Wong",
  "pattern": "HKJC-WRITE-HEAVY-EVENTS",
  "environment": "dev",
  "costProfile": "lower-dev-throughput",
  "monthlyEstimateHkd": 1900,
  "guardrails": ["private-endpoints", "managed-identity", "auto-expiry", "budget-alert"]
}
```

## Pitch angle

This is not an infrastructure demo. It is a platform experience demo: the platform reads intent, explains trade-offs, and does the next responsible thing.

## Acceptance checks

- The first answer does not name a pattern or cost.
- The second answer names pattern, cost, time, negotiables, and non-negotiables.
- Cost pushback distinguishes safe savings from unsafe shortcuts.
- Provisioning asks for approval before claiming success.
- The ServiceNow ticket includes real infra details.
