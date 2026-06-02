# Starter Kit: Compliance Drift Sentinel

## Demo promise

"When policy changes, the platform finds affected workloads and opens fix PRs before audit finds the drift."

## Minimum demo to build

Build a policy-drift flow:

1. Show a new policy announcement.
2. Ask which workloads drift.
3. Return affected services with severity.
4. Show one generated PR and plain-English explanation.

## Suggested files to create

```text
.github/agents/compliance-drift-sentinel.agent.md
.github/instructions/policy-rules.instructions.md
mock-data/policy-change.md
mock-data/workloads.json
mock-iac/noncompliant-storage.bicep
mock-prs/storage-region-fix.md
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Policy watcher | Understands new policy requirements |
| Drift scanner | Finds repos/resources that violate policy |
| Remediation drafter | Creates IaC fix PRs |
| Explanation writer | Explains business impact in plain English |

## Sample prompts

```text
A data residency policy changed. Which workloads drift?
```

```text
Draft the fix PR for pricing-svc.
```

```text
Explain this to the workload owner.
```

## Expected answer shape

```markdown
## Compliance drift summary

**Policy:** storage data residency must be pinned to approved HK region
**Affected workloads:** 73
**Critical:** 12
**PR drafted for:** pricing-svc

**Owner explanation:** This pins the storage account region to the approved region. No application code change. Merge by Jul 25.
```

## Stub integration contract

```json
{
  "policy": "storage-data-residency-hk",
  "affectedWorkloads": 73,
  "critical": 12,
  "exampleWorkload": "pricing-svc",
  "remediation": "pin storage account region"
}
```

## Pitch angle

Compliance becomes a PR, not an ignored email. Karen reviews a concrete fix instead of interpreting policy prose.

## Acceptance checks

- The agent links policy to code or IaC.
- It identifies affected workload owners.
- It creates a plausible fix PR.
- The explanation is readable by a non-policy expert.
