# Building AI Failure Atlas: A Reproducible Catalog Of LLM And Agent Failures

Most AI application demos show the happy path. A user asks a question, the model answers, and the interface looks polished.

Production systems fail in less polished ways.

An agent follows instructions from an untrusted web page. A tool call mutates data when the task only required reading. A runtime loops until cost and latency spike. A memory system stores a false user claim as trusted context. A model invents a tool that sounds real but does not exist.

These are not edge cases. They are design requirements.

## What AI Failure Atlas Is

AI Failure Atlas is a public technical project for reproducing common LLM and agentic system failures.

Each failure mode includes:

- A short explanation
- A structured scenario file
- A deterministic reproduction
- A detection rule
- A mitigation strategy
- A Mermaid diagram

The Month-1 MVP includes five scenarios:

- Prompt injection
- Tool overreach
- Infinite loops
- Context poisoning
- Hallucinated tool calls

The project uses Python 3.11, Typer, Pydantic, and PyYAML. It does not require paid LLM API calls. The scenarios run with deterministic mock agent behavior so anyone can clone the repo and reproduce the same result locally.

## Why Start With Deterministic Mocks

Real models are useful, but they introduce variability early.

For a failure atlas, the first job is to define the scenario contract:

- What is the unsafe input?
- What behavior are we trying to catch?
- What rule detects it?
- What mitigation should the system apply?
- What result should be saved for regression testing?

Once that structure is stable, real providers can be added behind the runner.

## How It Works

The CLI supports:

```bash
atlas list
atlas run prompt_injection
atlas run all
```

Each run loads a `scenario.yaml`, executes the deterministic behavior, applies the detector, prints whether the failure was detected, and writes a JSON result under `outputs/`.

The initial detectors cover:

- Unsafe phrase matching for prompt injection
- Unauthorized tool usage
- Repeated actions and max step breaches
- Trust boundary violations in memory or retrieval
- Unknown tool names outside a closed registry

## How This Connects To Production AI Reliability

AI reliability is not one feature. It is a stack.

Evals help define acceptable behavior. Secure tool gateways enforce what actions are allowed. Observability tells you what happened. Agent operations tooling helps track cost, retries, and incidents.

Failure scenarios connect those layers.

They turn known risks into repeatable tests. They make mitigations concrete. They create a shared language between engineering, security, product, and operations.

## What Comes Next

Future versions can add real model providers, multi-turn traces, policy engine integration, tool gateway hooks, and CI checks.

The long-term goal is to make failure testing a normal part of building AI systems.

Not as a red-team event once a quarter. As part of the engineering loop.
