# Starter Kit: Blessed Path Concierge

## Demo promise

"Karen asks an implementation question in the IDE and gets the HKJC-approved answer, not a generic internet answer."

## Minimum demo to build

Build a chat flow that answers one concrete engineering question using internal standards:

1. Ask how to implement retries/backoff.
2. Return the blessed HKJC approach.
3. Show a code snippet or patch.
4. Mention version and deprecation status.

## Suggested files to create

```text
.github/agents/blessed-concierge.agent.md
.github/instructions/blessed-patterns.instructions.md
internal-samples/servicebus_retry.py
mock-workload/app/publisher.py
mock-data/deprecations.json
```

## Agent roles

| Role | Responsibility |
|------|----------------|
| Blessed pattern concierge | Answers using approved platform guidance |
| Internal sample retriever | Finds code samples and snippets |
| Deprecation watcher | Warns when guidance changed |

## Sample prompts

```text
How should I do retries with backoff for Service Bus in our stack?
```

```text
Apply that to app/publisher.py.
```

```text
Is this still the current blessed pattern?
```

## Expected answer shape

```markdown
Use the HKJC Service Bus publisher wrapper with exponential backoff and bounded retries.

**Blessed pattern version:** 2026-05
**Library:** `hkjc-platform-messaging`
**Why this one:** it preserves idempotency, emits retry telemetry, and avoids unbounded retry storms.
```

## Stub integration contract

```json
{
  "question": "servicebus-retry-backoff",
  "blessedPatternVersion": "2026-05",
  "samplePath": "internal-samples/servicebus_retry.py",
  "deprecated": false
}
```

## Pitch angle

The platform appears inside the engineering question. Karen does not leave the IDE or trust random snippets.

## Acceptance checks

- The answer mentions HKJC-approved guidance.
- The sample is concrete enough to paste.
- The agent explains why the blessed approach matters.
- The answer includes currency or freshness of the guidance.
