# Spark 2 Solution: Endpoint Access Pre-Flight

## Solution summary

A Copilot agent detects when Karen's code calls an internal service, derives the required network and identity access, and drafts an approval-ready access request before she files a ticket.

## User experience

Karen adds a client for the internal odds API. The assistant notices the new dependency and says: `I found a call to the internal odds API. I drafted the access request for dev and UAT with source identity, destination, scope, and approval route.`

## What the solution does

- Detects outbound calls from code, imports, SDK usage, hostnames, and config.
- Identifies source workload, managed identity, environment, and destination API.
- Determines minimum access scope, such as read-only odds API access.
- Drafts an access request with security context already filled in.
- Routes dev/UAT access separately from production approval.

## Agent and tool composition

- Code intent detector for imports, URLs, clients, and network calls.
- Policy-aware access drafting skill for security request format.
- Approval routing agent for dev, UAT, and production approvers.
- Optional CMDB, ServiceNow, Entra ID, and firewall policy integrations.

## MVP demo

1. Add or reveal `OddsAPI()` in the code.
2. Ask the agent what access is needed.
3. Show the pre-filled access request.
4. Confirm dev/UAT submission.
5. Show production routed to the correct approver.

## Why it wins

Karen never has to learn CIDRs, firewall forms, or security routing. The platform translates code intent into the security team's language.
