# Spark 1 Solution: Onboard-by-Intent

## Solution summary

A Copilot-powered platform onboarding assistant reads Karen's repository, infers the workload shape, recommends the approved HKJC blessed pattern, estimates cost, and provisions a governed dev sandbox after approval.

## User experience

Karen opens the repo in VS Code and asks: `Read this repo and tell me what platform pattern I need.` The assistant inspects the code, dependencies, runtime profile, and README. It returns a concise workload summary, recommends the approved pattern, explains cost drivers, asks for lightweight governance approval, and then provisions a sandbox.

## What the solution does

- Detects workload type from code, dependencies, endpoints, storage usage, and event publishing behavior.
- Maps the workload to an HKJC blessed pattern.
- Explains expected infrastructure, monthly cost, provision time, and non-negotiable guardrails.
- Supports cost pushback by offering safe lower-cost variants.
- Produces a dev sandbox summary and a UAT ServiceNow change draft.

## Agent and tool composition

- Repo intent reader agent for code and dependency analysis.
- Blessed pattern catalog agent for pattern matching and cost explanation.
- Provisioning agent for IaC generation, sandbox provisioning, and ITIL handoff.
- Optional Azure MCP tools for resource creation, what-if validation, pricing, and policy checks.

## MVP demo

1. Show Karen's repo.
2. Ask the agent to identify the workload.
3. Ask for the recommended blessed pattern.
4. Push back on cost.
5. Choose lower dev throughput.
6. Approve the sandbox.
7. Generate the ServiceNow UAT ticket.

## Why it wins

It turns platform onboarding from a wiki-and-ticket journey into an intent-driven conversation. Karen does not need to know the platform catalog up front; the platform meets her inside the repo.
