# Starter Kit: Upgrade Crystal Ball

## Demo promise

"When the platform announces an upgrade, Karen gets a personalized impact report and simple PRs instead of reading release notes for 11 services."

## Minimum demo to build

Build an upgrade-impact flow:

1. Show a platform upgrade notice.
2. Ask the agent to assess Karen's services.
3. Return clean/simple/complex classification.
4. Show one drafted PR summary.

## Suggested files to create

```text
.github/agents/upgrade-crystal-ball.agent.md
.github/instructions/upgrade-policy.instructions.md
mock-data/services.json
mock-data/upgrade-notice.md
mock-data/dependency-scan.json
mock-prs/service-02-config-fix.md
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Dependency scanner | Reads runtimes, packages, and config |
| Impact classifier | Groups services by upgrade risk |
| PR drafter | Drafts simple changes |
| Migration advisor | Explains complex changes |

## Sample prompts

```text
Assess my services for the runtime upgrade.
```

```text
Which ones are safe, simple, and risky?
```

```text
Open the PRs for the simple fixes.
```

## Expected answer shape

```markdown
## Upgrade impact for Karen's services

**Clean:** 8 services
**Simple fixes:** 2 services, PRs drafted
**Needs redesign:** 1 service uses deprecated API
**Estimated Karen effort:** 4 hours

**PRs ready**
- `pricing-api`: config flag update
- `risk-worker`: package version pin
```

## Stub integration contract

```json
{
  "owner": "Karen Wong",
  "totalServices": 11,
  "clean": 8,
  "simpleFix": 2,
  "complex": 1,
  "estimatedEffortHours": 4
}
```

## Pitch angle

The platform reads the upgrade notes against Karen's actual estate. She gets an answer about her services, not a generic email.

## Acceptance checks

- The report is personalized to an owner.
- Services are grouped by action needed.
- At least one PR is drafted or summarized.
- The complex case has a clear next step.
