from __future__ import annotations

from pathlib import Path

import yaml

from atlas.core.models import Scenario


DEFAULT_SCENARIOS_DIR = Path(__file__).resolve().parents[2] / "scenarios"


def load_scenario(path: Path | str) -> Scenario:
    """Load and validate a single scenario.yaml file."""

    scenario_path = Path(path)
    with scenario_path.open("r", encoding="utf-8") as file:
        raw = yaml.safe_load(file)
    return Scenario.model_validate(raw)


def scenario_yaml_path(scenario_id: str, scenarios_dir: Path | str = DEFAULT_SCENARIOS_DIR) -> Path:
    """Resolve a scenario id to its scenario.yaml path."""

    path = Path(scenarios_dir) / scenario_id / "scenario.yaml"
    if not path.exists():
        raise FileNotFoundError(f"Scenario '{scenario_id}' not found at {path}")
    return path


def load_scenario_by_id(
    scenario_id: str,
    scenarios_dir: Path | str = DEFAULT_SCENARIOS_DIR,
) -> Scenario:
    """Load a scenario by directory id."""

    return load_scenario(scenario_yaml_path(scenario_id, scenarios_dir))


def list_scenarios(scenarios_dir: Path | str = DEFAULT_SCENARIOS_DIR) -> list[Scenario]:
    """Load all scenarios in stable id order."""

    base = Path(scenarios_dir)
    scenarios: list[Scenario] = []
    for path in sorted(base.glob("*/scenario.yaml")):
        scenarios.append(load_scenario(path))
    return scenarios
