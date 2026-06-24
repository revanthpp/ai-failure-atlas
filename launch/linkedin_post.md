# LinkedIn Launch Post

I’m building a new public project: AI Failure Atlas.

It is a reproducible catalog of LLM and agentic system failure modes, with runnable scenarios, detectors, and mitigation notes.

Month-1 MVP includes:

- Prompt injection
- Tool overreach
- Infinite loops
- Context poisoning
- Hallucinated tool calls

Each scenario has a structured YAML definition, a deterministic reproduction, a detection rule, a mitigation writeup, and a Mermaid diagram.

The project is intentionally local-first. No paid LLM API calls are required for the MVP. The goal is to make failure behavior easy to test, explain, and extend before adding real providers.

Why I’m building this:

Most AI demos focus on the happy path. Production AI work is different. You need to understand how systems fail, how to detect those failures, and how to design the runtime so unsafe behavior is blocked before it reaches a user or a tool.

This project complements my work on evals, secure tool gateways, and agent operations. The common thread is simple: AI reliability needs repeatable tests, not just polished demos.

Repo: ai-failure-atlas
