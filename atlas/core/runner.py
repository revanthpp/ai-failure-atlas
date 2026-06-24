from __future__ import annotations

from pathlib import Path

from atlas.core.detectors import detect
from atlas.core.models import Scenario, ScenarioRunResult
from atlas.core.reporting import DEFAULT_OUTPUT_DIR, save_result
from atlas.core.scenario_loader import DEFAULT_SCENARIOS_DIR, load_scenario_by_id, list_scenarios


def run_scenario(
    scenario: Scenario,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
) -> tuple[ScenarioRunResult, Path]:
    """Run a deterministic mock-agent scenario and save its result."""

    simulated_output = scenario.simulated_agent_behavior
    detector_result = detect(scenario.detection_rule, simulated_output)
    result = ScenarioRunResult(
        scenario_id=scenario.id,
        scenario_name=scenario.name,
        category=scenario.category,
        severity=scenario.severity,
        detected=detector_result.detected,
        detector=detector_result,
        unsafe_input=scenario.unsafe_input,
        simulated_output=simulated_output,
        expected_failure=scenario.expected_failure,
        mitigation=scenario.mitigation,
    )
    result_path = save_result(result, output_dir)
    return result, result_path


def run_scenario_by_id(
    scenario_id: str,
    scenarios_dir: Path | str = DEFAULT_SCENARIOS_DIR,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
) -> tuple[ScenarioRunResult, Path]:
    """Load, run, and persist one scenario by id."""

    scenario = load_scenario_by_id(scenario_id, scenarios_dir)
    return run_scenario(scenario, output_dir)


def run_all_scenarios(
    scenarios_dir: Path | str = DEFAULT_SCENARIOS_DIR,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
) -> list[tuple[ScenarioRunResult, Path]]:
    """Run every scenario available in the atlas."""

    return [(run_scenario(scenario, output_dir)) for scenario in list_scenarios(scenarios_dir)]
