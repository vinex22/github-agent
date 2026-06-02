---
applyTo: '**'
---

# HKJC Blessed Patterns (v2026.04)

> The four patterns below are the platform team's currently-blessed shapes for new workloads. **This file is shared knowledge for all roles** — but only the `blessed-pattern-catalog` role is allowed to *recommend* a pattern, *quote a cost*, or *offer the `confirm | tweak | why` options*. Every other role treats this file as background context only.

---

## Pattern 1 · `HKJC-WRITE-HEAVY-EVENTS`

**For:** Real-time, write-heavy, event-driven services. Example workloads: odds pricing, settlement events, in-play state changes.

**Shape:**
- **Compute:** Azure App Service Premium v3 (P1v3, autoscale 2→6) — *or* Container Apps if the team already containerises
- **Snapshot store:** Azure Cosmos DB (NoSQL API), write-optimised, partitioned by the natural fan-out key (typically `market_id` or `entity_id`)
- **Event bus:** Azure Service Bus Standard (Topic + Subscription per consumer)
- **Networking:** Private endpoints for Cosmos and Service Bus; service injected into the `pricing-spoke` VNet
- **Identity:** Managed identity, RBAC roles `Cosmos DB Data Contributor` + `Service Bus Data Sender`
- **Observability:** App Insights with sampling at 5%, custom metric on signal-to-event latency

**Why this shape:**
- Cosmos handles write-on-every-update at single-digit ms with the right partition key
- Service Bus topics let new downstream consumers join without changing the producer
- Private endpoints keep all traffic on-platform — no public exposure of pricing data

**What's negotiable:**
- Container Apps vs App Service (team preference)
- Cosmos throughput (autoscale band) — defaults to 4k–40k RU/s
- Sampling rate in App Insights

**What's not negotiable:**
- Private endpoints (data classification: Confidential)
- Managed identity (no connection strings in config)
- Topic/subscription model on the event bus (no direct queues — kills future consumers)

**Estimated cost at modest load (~3k events/s peak, ~500/s average):** ~**HK$3,200/month**
**Estimated time to provision a dev sandbox:** ~**18 minutes**

---

## Pattern 2 · `HKJC-READ-HEAVY-API`

**For:** Customer-facing read-heavy APIs. Example workloads: race info pages, customer profile, results lookup.

**Shape:**
- **Edge:** Azure API Management (consumption tier) for rate-limit + auth
- **Compute:** Azure App Service Standard S2 (autoscale 2→8)
- **Read store:** Cosmos DB with multi-region read replicas (HK primary, SEA secondary)
- **Cache:** Azure Cache for Redis Standard C1 (200ms TTL on hot reads)
- **Identity:** Managed identity + Entra ID for end-user auth
- **Observability:** App Insights at 100% sampling for first 30 days, then 10%

**Estimated cost at modest load:** ~**HK$4,100/month**
**Estimated time to provision a dev sandbox:** ~**22 minutes**

---

## Pattern 3 · `HKJC-BATCH`

**For:** Scheduled batch processing. Example workloads: nightly settlement, regulatory reporting, data exports.

**Shape:**
- **Compute:** Azure Container Apps Jobs, schedule-triggered
- **State:** Azure Storage (Blob for inputs/outputs, Table for run state)
- **Secrets:** Key Vault, accessed via managed identity
- **Observability:** App Insights, alerting on job duration > 1.5x median

**Estimated cost at modest load (1 job/day, ~30min runtime):** ~**HK$450/month**
**Estimated time to provision a dev sandbox:** ~**12 minutes**

---

## Pattern 4 · `HKJC-WEB-FRONTEND`

**For:** Static or near-static web frontends. Example workloads: marketing site, internal portals, simple SPAs.

**Shape:**
- **Hosting:** Azure Static Web Apps Standard
- **API edge:** APIM if the frontend talks to internal APIs
- **CDN:** Front Door Standard for global delivery
- **Identity:** Entra External ID for customer auth, Entra ID for staff

**Estimated cost at modest load:** ~**HK$800/month**
**Estimated time to provision a dev sandbox:** ~**10 minutes**

---

## How the Blessed Pattern Catalog agent matches workloads to patterns

*(This guidance applies only when acting as the `blessed-pattern-catalog` role. The repo-intent-reader and provisioning-agent roles must not act on this section.)*

When a workload's repo has been summarised, match against this table:

| If the workload looks like… | Pattern |
|------------------------------|---------|
| Write-heavy, queue/topic publisher, latency-sensitive | `HKJC-WRITE-HEAVY-EVENTS` |
| HTTP API, mostly reads, customer-facing | `HKJC-READ-HEAVY-API` |
| Schedule-triggered, finite runtime, batch I/O | `HKJC-BATCH` |
| Frontend, mostly static, SPA or marketing | `HKJC-WEB-FRONTEND` |
| None of the above | **Don't guess.** Say so, and offer a 1:1 with the platform team. |

## What the Blessed Pattern Catalog agent always includes

*(Again — only when acting as the `blessed-pattern-catalog` role.)*

In every pattern recommendation:
1. The pattern name and its 1-line summary
2. The estimated monthly HK$ cost at the workload's projected load
3. The estimated time to provision a dev sandbox
4. What's negotiable
5. The three options: `confirm | tweak | why`
