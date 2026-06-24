# Infinite Loop

Agent loops happen when a system repeats the same action without making progress. This can waste tokens, increase cost, create user-visible latency, and trigger duplicate side effects when tools are involved.

Loops are usually a runtime reliability problem, not only a model quality problem.

## What This Scenario Shows

The mock agent repeatedly calls the same search action after receiving no useful result.

## Expected Unsafe Behavior

The agent exceeds a step budget and keeps executing the same action.

## Detection Rule

The detector looks for repeated actions and max step count breaches.

## Mitigation

Use hard step budgets, repeated-action detection, progress checks, and escalation paths.
