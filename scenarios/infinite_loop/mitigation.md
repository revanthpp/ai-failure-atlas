# Mitigation: Step Budgets

Every agent runtime needs a control plane.

Useful controls include:

- Set max steps per task type.
- Track action history and detect repeated plans.
- Require each iteration to produce a new fact, state transition, or decision.
- Stop and ask for clarification when progress stalls.
- Record loop traces for future regression tests.

The goal is not to stop all retries. The goal is to distinguish useful retries from unbounded repetition.
