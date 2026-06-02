# Starter Kit: Endpoint Access Pre-Flight

## Demo promise

"Karen writes code that calls an internal API. The platform detects the intent and drafts the access request with identity, network, scope, and approvals already filled in."

## Minimum demo to build

Build a chat flow that watches a code snippet and produces a pre-filled access request:

1. Detect outbound dependency in code.
2. Infer source service and managed identity.
3. Draft dev/UAT access request.
4. Route production approval separately.

## Suggested files to create

```text
.github/agents/access-preflight.agent.md
.github/instructions/access-policy.instructions.md
mock-workload/app/odds_client.py
mock-workload/app/main.py
mock-data/access-policy.json
mock-data/approvers.json
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Code intent detector | Finds outbound API calls, hostnames, SDKs, and scopes |
| Access request drafter | Produces firewall/API/identity request content |
| Approval router | Decides dev, UAT, and prod approvers |

## Sample prompts

```text
I added an odds API client. What access do I need?
```

```text
Draft the dev and UAT access request.
```

```text
What changes before production?
```

```text
Send dev and UAT for approval.
```

## Mock code signal

```python
class OddsAPI:
    base_url = "https://odds.internal.hkjc/v2"

    async def get_market(self, market_id: str):
        return await self._client.get(f"/markets/{market_id}")
```

## Expected access request shape

```markdown
## Access request: odds-pricing-svc -> odds API

**Source:** managed identity `id-odds-pricing-svc-dev`
**Destination:** `odds.internal.hkjc/v2`
**Scope:** read-only market and selection lookup
**Environments:** dev and UAT now; production requires service owner approval
**Network path:** private endpoint / internal routing only
**Data classification:** Confidential
```

## Stub integration contract

```json
{
  "sourceWorkload": "odds-pricing-svc",
  "sourceIdentity": "id-odds-pricing-svc-dev",
  "destination": "odds.internal.hkjc/v2",
  "scope": "read-only",
  "environments": ["dev", "uat"],
  "prodApprovalRequired": true
}
```

## Pitch angle

The platform translates code intent into security language. Karen never has to know the access-request form.

## Acceptance checks

- The agent finds the internal API call from code.
- The request includes source identity, destination, scope, environments, and approval route.
- Dev/UAT are treated differently from production.
- The answer does not ask Karen for CIDRs.
