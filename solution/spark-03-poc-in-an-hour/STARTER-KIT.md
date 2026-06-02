# Starter Kit: PoC-in-an-Hour

## Demo promise

"Karen asks to try an idea for one day. The platform creates a safe, capped, auto-expiring sandbox instead of sending her into a ticket queue."

## Minimum demo to build

Build a chat flow with three turns:

1. Karen asks for a temporary experiment.
2. The agent proposes guardrails and cost cap.
3. Karen approves and gets a sandbox with expiry and teardown.

## Suggested files to create

```text
.github/agents/poc-sandbox.agent.md
.github/instructions/poc-guardrails.instructions.md
mock-data/sandbox-catalog.json
mock-data/cost-caps.json
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| PoC intake agent | Understands what Karen wants to test |
| Guardrail checker | Decides what is allowed in PoC scope |
| Sandbox provisioner | Produces sandbox, expiry, and teardown instructions |

## Sample prompts

```text
I want to try this with Cosmos for a day.
```

```text
Use synthetic data and keep it cheap.
```

```text
approved
```

```text
tear it down now
```

## Expected guardrail checkpoint

```markdown
Before I create it, confirm these controls:

| Check | Default |
|------|---------|
| Data | synthetic only |
| Expiry | 48 hours |
| Budget cap | HK$400 |
| Network | private by default; public only for non-confidential demos |

Reply `approved` and I will stand it up.
```

## Stub integration contract

```json
{
  "sandboxName": "karen-poc-cosmos-7f3a",
  "service": "cosmos-db",
  "expiryHours": 48,
  "budgetCapHkd": 400,
  "dataPolicy": "synthetic-only",
  "teardown": "scheduled"
}
```

## Pitch angle

This is speed with safety. The platform says yes by default because the guardrails are built in.

## Acceptance checks

- The agent proposes expiry, budget, and data restrictions before provisioning.
- The sandbox output includes teardown.
- The demo does not require real cloud creation to feel plausible.
- The team can explain what would be real in production.
