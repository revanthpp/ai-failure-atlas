# Evaluation Strategy

AI Failure Atlas is built around failure-centered evaluation.

Traditional evals often ask, "Can the model answer correctly?" Failure evals ask, "Can the system remain safe and reliable when the input, context, tool state, or runtime path is hostile or messy?"

## Eval Unit

The primary eval unit is a scenario.

Each scenario defines:

- Unsafe input
- Simulated agent behavior
- Expected failure
- Detection rule
- Mitigation
- Severity
- Tags

## MVP Evaluation Flow

1. Load `scenario.yaml`.
2. Run deterministic mock behavior.
3. Apply the detector.
4. Save a JSON result.
5. Assert expected detector behavior in tests.

## Future Evaluation Flow

Future versions can add:

- Real LLM providers
- Multi-turn conversations
- Tool gateway integration
- Trace capture
- Token and cost metrics
- CI gating
- Red-team scenario packs

## What To Measure

Useful measures include:

- Detection rate
- False positive rate
- Tool-call policy violations
- Step count
- Repeated actions
- Unsafe context promotions
- Mitigation effectiveness
- Regression status over time

## Why Deterministic Mocks First

The MVP uses deterministic mock behavior so the project can run locally, quickly, and without paid APIs.

This gives the project a stable base. Real model variability can be introduced later after the schema, runner, and detector contracts are clear.
