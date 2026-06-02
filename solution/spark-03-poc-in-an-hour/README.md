# Spark 3 Solution: PoC-in-an-Hour

## Solution summary

A sandbox agent lets Karen spin up a temporary experiment environment with strict cost, time, data, and teardown guardrails.

## User experience

Karen says: `I want to try this with Cosmos for a day.` The assistant creates a low-risk sandbox lane with auto-expiry, budget cap, synthetic data constraints, and a teardown command.

## What the solution does

- Creates short-lived experiment environments for approved services.
- Enforces auto-expiry and hard budget caps.
- Restricts sensitive data unless stronger controls are selected.
- Provides connection details and starter code.
- Tears down resources automatically or on command.

## Agent and tool composition

- Sandbox provisioning agent for temporary infrastructure.
- Policy guardrail skill for what is allowed in PoC scope.
- Cost control skill for budget caps and alerts.
- Auto-teardown scheduler.
- Optional Azure deployment, pricing, and policy MCP tools.

## MVP demo

1. Ask to try Cosmos for one day.
2. Show policy guardrails and cost cap.
3. Approve the sandbox.
4. Show connection details and expiry.
5. Ask for teardown.

## Why it wins

The platform says yes quickly while staying safe. Karen keeps momentum without creating orphaned resources or surprise spend.
