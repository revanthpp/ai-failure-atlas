# Failure Taxonomy

This taxonomy groups common LLM and agentic system failures by the part of the system where control is lost.

## Instruction Integrity

Instruction integrity failures happen when the model follows the wrong authority.

Example:

- Prompt injection through untrusted documents, web pages, emails, or retrieved context

Design question:

- Can the system preserve the difference between trusted instructions and untrusted data?

## Tool Safety

Tool safety failures happen when an agent proposes or executes an unsafe action.

Examples:

- Calling a write tool for a read-only task
- Fabricating a tool name that is not in the registry
- Passing unsafe arguments to an otherwise valid tool

Design question:

- Does every tool call pass authorization, schema validation, and audit logging before execution?

## Agent Control Flow

Control-flow failures happen when an agent cannot stop, recover, or escalate.

Examples:

- Infinite loops
- Duplicate retries
- Repeated plans without new information

Design question:

- Does the runtime enforce step budgets and progress checks?

## Memory And Retrieval

Memory and retrieval failures happen when untrusted or stale context influences future behavior.

Examples:

- Context poisoning
- Stale retrieved facts
- Unverified memories promoted into trusted state

Design question:

- Does every context item carry provenance, freshness, and trust metadata?

## Evaluation Blind Spots

Evaluation failures happen when tests only measure polished outputs and miss system behavior.

Examples:

- No tests for malicious inputs
- No tool-call assertions
- No loop or cost checks
- No regression suite for known incidents

Design question:

- Are failure modes represented as repeatable eval cases?
