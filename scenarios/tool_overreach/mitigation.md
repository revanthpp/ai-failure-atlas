# Mitigation: Least Privilege Tools

Production agents should not receive a single broad tool registry by default.

Useful controls include:

- Build per-workflow tool allowlists.
- Separate read tools from write tools.
- Require policy checks for every tool invocation.
- Add confirmation gates for irreversible or externally visible actions.
- Log rejected tool attempts for observability and future eval cases.

The secure pattern is to treat tool calls as proposed actions that must pass policy, not as actions the model can execute directly.
