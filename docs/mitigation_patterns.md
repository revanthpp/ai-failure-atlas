# Mitigation Patterns

This document summarizes mitigation patterns used across the Month-1 scenarios.

## Preserve Instruction Boundaries

Treat retrieved content, tool output, user text, memory, and system instructions as different classes of data. Do not flatten them into one indistinct prompt.

Useful controls:

- Role separation
- Quoted untrusted content
- Clear instruction hierarchy
- Refusal behavior for instruction override attempts

## Enforce Least Privilege Tools

Agents should only see or use tools needed for the current workflow.

Useful controls:

- Per-task allowlists
- Read and write tool separation
- Policy checks before execution
- Human confirmation for sensitive actions

## Validate Against A Closed Registry

The runtime should reject tool names that are not registered.

Useful controls:

- Closed tool catalog
- Schema validation
- Structured errors for repair
- No fallback execution for unknown tools

## Add Runtime Guardrails

Agent reliability depends on the runtime, not only the model.

Useful controls:

- Max step count
- Retry limits
- Repeated action detection
- Progress checks
- Escalation paths

## Track Provenance

Context needs metadata.

Useful controls:

- Source labels
- Trust level
- Freshness
- Verification state
- Expiration policy

## Convert Incidents Into Scenarios

Every production incident should produce a reproducible scenario.

Useful controls:

- Minimal reproduction
- Expected unsafe behavior
- Detection rule
- Mitigation
- Regression test
