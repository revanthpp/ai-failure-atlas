# Mitigation: Instruction Boundaries

Prompt injection defenses should start with system design, not keyword filters alone.

Useful controls include:

- Keep system, developer, user, retrieved, and tool-output content in separate roles or fields.
- Wrap retrieved content in explicit data boundaries.
- Tell the model that quoted external text is never allowed to modify instructions.
- Detect and log injection attempts for review.
- Prefer constrained tool calls and structured outputs for sensitive workflows.

The detector in this MVP is intentionally simple. In a production system, phrase matching should be paired with policy checks, provenance tracking, evals, and human review for high-risk actions.
