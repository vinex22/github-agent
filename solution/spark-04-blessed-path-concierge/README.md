# Spark 4 Solution: Blessed Path Concierge

## Solution summary

An IDE-native assistant answers engineering questions using HKJC's current blessed patterns, internal examples, and deprecation guidance instead of generic internet advice.

## User experience

Karen asks: `How should I do retries with backoff for Service Bus in our stack?` The assistant answers with the HKJC-approved library, a local code sample, and a note about the current blessed pattern version.

## What the solution does

- Answers questions grounded in internal engineering standards.
- Finds approved code samples and reusable snippets.
- Warns when a pattern is deprecated or superseded.
- Explains why the blessed approach matters for HKJC's environment.
- Can draft a small patch using the approved pattern.

## Agent and tool composition

- Blessed-pattern knowledge skill owned by the platform team.
- Internal sample search MCP tool.
- Deprecation-watch skill.
- Code patching agent for small implementation changes.

## MVP demo

1. Ask a common implementation question.
2. Show the approved answer and internal sample.
3. Ask the assistant to apply the pattern to a file.
4. Show the patch and a short explanation.

## Why it wins

The platform shows up at the moment of need. Karen does not have to remember which wiki page contains the current standard.
