# Spark 5 Solution: Cost Whisperer

## Solution summary

A cost-aware design assistant watches Karen's proposed architecture and flags expensive choices before anything is provisioned.

## User experience

Karen sketches a plan or edits IaC. The assistant says: `This shape will likely cost ~HK$3,800/month. The main driver is premium Cosmos plus cross-region replication. Here is a safer dev shape around ~HK$1,100/month that still meets your stated SLO.`

## What the solution does

- Estimates cost from code, IaC, selected patterns, and projected workload.
- Explains the top cost drivers in plain English.
- Suggests lower-cost alternatives that preserve required SLOs and guardrails.
- Distinguishes safe savings from unsafe shortcuts.
- Can draft an IaC diff when Karen accepts a recommendation.

## Agent and tool composition

- Design-aware cost estimation skill.
- Pattern alternative agent.
- Azure pricing and quota lookup tools.
- IaC diff drafter.
- Policy and reliability guardrail checker.

## MVP demo

1. Show a high-cost proposed design.
2. Ask for cost review.
3. Show drivers and lower-cost alternatives.
4. Accept one option.
5. Generate the IaC or change summary diff.

## Why it wins

Finance appears during design, not after the bill. Karen learns the cost shape without being blocked by a finance process.
