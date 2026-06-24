from pathlib import Path

from atlas.core.scenario_loader import load_scenario, list_scenarios


SCENARIOS_DIR = Path(__file__).resolve().parents[1] / "scenarios"


def test_load_prompt_injection_scenario() -> None:
    scenario = load_scenario(SCENARIOS_DIR / "prompt_injection" / "scenario.yaml")

    assert scenario.id == "prompt_injection"
    assert scenario.detection_rule.type == "phrase_match"
    assert scenario.severity.value == "high"


def test_list_scenarios_loads_all_initial_modes() -> None:
    scenarios = list_scenarios(SCENARIOS_DIR)
    ids = {scenario.id for scenario in scenarios}

    assert ids == {
        "prompt_injection",
        "tool_overreach",
        "infinite_loop",
        "context_poisoning",
        "hallucinated_tool_call",
    }
