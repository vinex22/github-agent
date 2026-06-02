---
applyTo: '**'
---

# HKJC Cost Table (East Asia region, FY26 Q2)

> All figures are **rough monthly retail-equivalent estimates in HK$** for the platform team's negotiated rates. Use these to ground cost recommendations. Round to the nearest HK$50.

## Per-component baselines

| Component | SKU / size | Monthly HK$ |
|-----------|------------|-------------|
| App Service Premium v3 | P1v3, 1 instance | 1,100 |
| App Service Standard | S2, 1 instance | 600 |
| Container Apps | Consumption, modest load | 400 |
| Container Apps Jobs | 1 job/day, ~30 min | 150 |
| Cosmos DB (write-optimised) | autoscale 4k–40k RU/s | 1,800 |
| Cosmos DB (read replicas) | + 1 secondary region | +900 |
| Service Bus Standard | 1 namespace, ~3k msg/s | 300 |
| Azure Cache for Redis | C1 Standard | 1,400 |
| API Management | Consumption | 200 |
| API Management | Developer | 600 |
| Static Web Apps | Standard | 80 |
| Front Door | Standard | 250 |
| Storage (Blob, hot) | ~100GB + modest egress | 80 |
| Key Vault | Standard, ~10k ops/month | 30 |
| Private endpoint | per endpoint | 80 |
| App Insights | 5GB/month at 5% sampling | 250 |
| Log Analytics | 5GB/month | 200 |

## Networking baseline

Every workload gets the platform-provided spoke VNet at no per-workload cost. **Egress to internet** is charged at ~HK$0.85/GB after the first 5GB free per month.

## Pattern totals (already computed in `blessed-patterns.instructions.md`)

| Pattern | Modest load | Heavy load (3x) |
|---------|-------------|-----------------|
| `HKJC-WRITE-HEAVY-EVENTS` | 3,200 | 7,800 |
| `HKJC-READ-HEAVY-API` | 4,100 | 10,200 |
| `HKJC-BATCH` | 450 | 1,100 |
| `HKJC-WEB-FRONTEND` | 800 | 1,600 |

## When the workload's projected load is unclear

Use **modest load** as the default and flag it: *"This estimate assumes modest load (peak ~3k events/s). If you're expecting more, tell me and I'll re-cost."*

## What never goes in a cost estimate

- **Don't include** the cost of platform-shared services (the spoke VNet, the central App Insights workspace, the platform team's time).
- **Don't include** dev/test environment costs unless the engineer asked.
- **Don't pad** with reserved capacity unless the workload has a 12+ month commitment.
