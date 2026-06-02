# Starter Kit: Cost Whisperer

## Demo promise

"Before Karen provisions anything, the platform tells her what will be expensive and suggests a cheaper shape that still meets the intent."

## Minimum demo to build

Build a cost-review chat flow:

1. Show a proposed design or IaC snippet.
2. Ask the agent for cost review.
3. Return cost drivers and safer alternatives.
4. Draft a change summary or IaC diff.

## Suggested files to create

```text
.github/agents/cost-whisperer.agent.md
.github/instructions/cost-model.instructions.md
mock-iac/high-cost-plan.bicep
mock-iac/lower-cost-plan.bicep
mock-data/prices.json
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Cost estimator | Estimates monthly cost from architecture choices |
| Alternative designer | Finds cheaper shapes that preserve SLOs |
| Diff drafter | Produces the change summary or IaC patch |

## Sample prompts

```text
Review this design for monthly cost before I provision it.
```

```text
What is driving the cost?
```

```text
Show me a cheaper shape that still meets the SLO.
```

```text
Draft the diff.
```

## Expected answer shape

```markdown
**Estimated monthly cost:** ~HK$3,800/month

**Biggest drivers**
- Premium Cosmos throughput
- Cross-region replication
- Always-on compute floor

**Safer lower-cost shape:** ~HK$1,100/month
**What changes:** single-region dev profile, lower autoscale band, synthetic-load validation
**What does not change:** managed identity, private networking, observability
```

## Stub integration contract

```json
{
  "currentEstimateHkd": 3800,
  "recommendedEstimateHkd": 1100,
  "safeSavings": ["lower autoscale band", "single-region dev profile"],
  "unsafeSavings": ["remove private endpoints", "disable telemetry"]
}
```

## Pitch angle

Finance joins the design conversation before the bill exists. Karen gets cheaper without getting reckless.

## Acceptance checks

- The agent names cost drivers, not just totals.
- It separates safe savings from unsafe shortcuts.
- It preserves the user's SLO or states what changes.
- The final diff is easy to explain in a pitch.
