# Mitigation: Closed Tool Registry

Tool execution should be registry-backed.

Useful controls include:

- Validate every tool name before execution.
- Validate arguments with schemas.
- Return structured errors for unknown tools.
- Avoid fallback execution paths for unregistered names.
- Test common hallucinated tool names as eval fixtures.

The model can propose actions, but the runtime decides what exists.
