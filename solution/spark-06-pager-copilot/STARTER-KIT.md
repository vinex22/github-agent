# Starter Kit: Pager Co-pilot

## Demo promise

"When the pager fires, the platform has already assembled the first 20 minutes of triage: likely causes, evidence, runbook section, and who else is awake."

## Minimum demo to build

Build an incident briefing flow:

1. Show an alert payload.
2. Ask the agent for first triage.
3. Return likely causes with evidence.
4. Draft the incident-channel update.

## Suggested files to create

```text
.github/agents/pager-copilot.agent.md
.github/instructions/incident-triage.instructions.md
mock-data/alert.json
mock-data/deploy-history.json
mock-data/telemetry.json
mock-data/runbook.md
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Alert interpreter | Understands symptom, service, and severity |
| Change correlator | Links symptom to deploys and config changes |
| Runbook retriever | Finds the right response procedure |
| Incident briefer | Posts concise update to the channel |

## Sample prompts

```text
The pricing service pager fired. Give me first triage.
```

```text
What changed in the last 24 hours?
```

```text
Draft the incident channel update.
```

## Expected answer shape

```markdown
## Incident brief: odds-pricing-svc latency spike

**Symptom:** p99 latency spike at 02:47
**Most likely causes**
1. Deploy at 22:15 changed connection pool config
2. Odds API request volume increased 3x
3. Cosmos throttled 14 times

**Runbook:** section 4.2, latency caused by dependency or throughput pressure
**Next safe action:** raise Cosmos autoscale band for 30 minutes and watch p99
```

## Stub integration contract

```json
{
  "service": "odds-pricing-svc",
  "alert": "p99-latency-high",
  "suspectedCauses": ["deploy-change", "dependency-spike", "cosmos-throttle"],
  "runbookSection": "4.2"
}
```

## Pitch angle

The platform does the orientation work before Karen wakes up. She starts with context, not a blank dashboard.

## Acceptance checks

- The agent gives evidence for each likely cause.
- It references a runbook section.
- It identifies safe next actions.
- The incident-channel update is concise and believable.
