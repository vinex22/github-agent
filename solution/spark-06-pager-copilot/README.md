# Spark 6 Solution: Pager Co-pilot

## Solution summary

An incident assistant prepares the first 20 minutes of triage before Karen opens her laptop by correlating alerts, changes, telemetry, and runbooks.

## User experience

The pager fires. The assistant posts in the incident channel: `p99 latency spiked at 02:47. Likely causes: deploy changed connection pool config, odds API traffic tripled, Cosmos throttled 14 times. Runbook section 4.2 applies.`

## What the solution does

- Correlates alert symptoms with recent deploys, config changes, dependency health, and telemetry.
- Finds the right runbook section automatically.
- Identifies who is on call and who should be paged next.
- Produces a concise incident briefing.
- Suggests safe first actions and evidence to collect.

## Agent and tool composition

- Change-correlation agent.
- Runbook-aware retrieval skill.
- Incident triage agent.
- Azure Monitor, App Insights, deployment history, and chat integration tools.

## MVP demo

1. Show an incident alert.
2. Ask the agent for first triage.
3. Show likely causes, evidence links, and runbook section.
4. Ask for the incident channel update.

## Why it wins

Karen starts from context, not confusion. The platform does the orientation work while she is still waking up.
