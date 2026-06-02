---
applyTo: '**'
---

# HKJC Naming & Lifecycle Conventions

## Sandbox naming

When provisioning a dev sandbox, the resource group name follows:

```
rg-{workload-name}-{env}-{shortid}
```

Where:
- `{workload-name}` — the repo name, lowercased, hyphens preserved (e.g. `odds-pricing-svc`)
- `{env}` — one of `dev`, `uat`, `prod`
- `{shortid}` — 4-character random suffix (e.g. `7f3a`)

Example: `rg-odds-pricing-svc-dev-7f3a`

## Sandbox lifecycle

| Environment | Auto-expiry | Cost cap | Promotion path |
|-------------|-------------|----------|----------------|
| `dev` | 14 days, renewable | HK$500/month soft cap, alert at 80% | manual promote to `uat` |
| `uat` | 30 days from last activity | HK$1,500/month | platform team review to `prod` |
| `prod` | none | per workload's approved budget | — |

## Connection details delivery

After provisioning, post the following to the workload team's chat channel (default: `#team-{workload-name}`):

- Resource group name
- Endpoint URLs (one per service in the pattern)
- Managed identity client ID
- A one-paragraph "what to do next" with sample code link
- The auto-expiry date in plain English (*"This sandbox will be torn down on Friday, May 29 unless you promote or extend"*)

## Tags applied automatically

Every resource provisioned via the platform gets:

| Tag | Value |
|-----|-------|
| `hkjc:owner` | the engineer who confirmed |
| `hkjc:workload` | the repo name |
| `hkjc:env` | dev / uat / prod |
| `hkjc:pattern` | the blessed pattern name (e.g. `HKJC-WRITE-HEAVY-EVENTS`) |
| `hkjc:expires` | ISO date for sandboxes; `never` for prod |
| `hkjc:cost-center` | inherited from the workload team's registration |

## What we never name with personal info

Resource names never contain a person's name, even for sandboxes. The `hkjc:owner` tag is the source of truth.
