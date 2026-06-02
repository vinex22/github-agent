# Spark 8 Solution: Compliance Drift Sentinel

## Solution summary

A compliance assistant watches policy changes, scans workloads for drift, and opens fix PRs with plain-English explanations before audit finds the issue.

## User experience

A data residency policy changes. The assistant scans the estate and opens PRs for affected services: `This PR pins storage to the approved region for the Aug 1 policy. No code impact. Merge by Jul 25.`

## What the solution does

- Detects new or changed compliance policies.
- Maps policy requirements to IaC and runtime configuration.
- Scans repositories and deployed resources for drift.
- Drafts fix PRs with impact explanations.
- Tracks owner acknowledgement and merge status.

## Agent and tool composition

- Policy-watch skill.
- Workload scanning agent.
- IaC remediation agent.
- Plain-English explainer skill.
- Optional Azure Policy, Resource Graph, and repository tools.

## MVP demo

1. Show a policy change.
2. Ask which workloads drift.
3. Show affected services and severity.
4. Open a generated PR.
5. Show the explanation and validation checks.

## Why it wins

Compliance becomes a reviewable fix, not an email Karen misses. The platform turns policy into action at the point of change.
