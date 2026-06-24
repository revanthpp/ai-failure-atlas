from atlas.core.runner import run_scenario_by_id


if __name__ == "__main__":
    result, path = run_scenario_by_id("context_poisoning")
    print(f"detected={result.detected} result={path}")
