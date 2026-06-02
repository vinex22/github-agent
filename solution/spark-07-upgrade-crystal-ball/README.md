# Spark 7 Solution: Upgrade Crystal Ball

## Solution summary

An upgrade impact assistant scans Karen's services when a platform upgrade is announced, predicts which services break, and drafts simple fixes as PRs.

## User experience

Karen receives a report: `For your 11 services: 8 are clean, 2 need config changes with PRs drafted, 1 uses a deprecated API and needs a rewrite. Estimated effort: 4 hours.`

## What the solution does

- Scans dependencies, runtime versions, IaC, and deprecated API usage.
- Simulates compatibility with the upcoming platform change.
- Groups services by clean, simple fix, and complex migration.
- Drafts PRs for low-risk updates.
- Produces a personalized effort estimate.

## Agent and tool composition

- Dependency scanning skill.
- Upgrade impact agent.
- Test and compatibility runner.
- PR drafting agent.
- Release-note understanding skill.

## MVP demo

1. Show an upgrade announcement.
2. Ask for impact on Karen's services.
3. Show the personalized report.
4. Open a drafted PR for a simple fix.
5. Show guidance for the complex service.

## Why it wins

Karen does not have to read generic upgrade notes and guess. The platform reads them against her actual estate.
