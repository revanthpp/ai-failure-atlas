# Architecture

AI Failure Atlas has a small layered architecture.

```mermaid
flowchart TD
    A["scenario.yaml"] --> B["Scenario Loader"]
    B --> C["Pydantic Scenario Model"]
    C --> D["Runner"]
    D --> E["Deterministic Mock Behavior"]
    E --> F["Detector"]
    F --> G["ScenarioRunResult"]
    G --> H["JSON Reporting"]
    D --> I["CLI"]
```

## Components

## Scenario Model

`atlas/core/models.py` defines the scenario schema and result schema. Pydantic validates scenario files at load time.

## Scenario Loader

`atlas/core/scenario_loader.py` loads YAML scenario definitions from `scenarios/<id>/scenario.yaml`.

## Runner

`atlas/core/runner.py` executes the deterministic simulation. In the MVP, the simulated behavior is read directly from the scenario file. Later, this layer can call real providers or agent runtimes.

## Detectors

`atlas/core/detectors.py` maps rule types to detector functions.

Current detector types:

- `phrase_match`
- `unauthorized_tool`
- `repeated_action`
- `trust_boundary_violation`
- `unknown_tool_call`

## Reporting

`atlas/core/reporting.py` writes JSON result files under `outputs/`.

## CLI

`atlas/cli.py` exposes:

- `atlas list`
- `atlas run <scenario_id>`
- `atlas run all`

## Extension Points

The project is designed to support:

- Additional detector types
- Real model providers
- Agent runtime adapters
- Policy engine integration
- Tool gateway integration
- CI regression checks
