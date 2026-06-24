from __future__ import annotations

import json
from pathlib import Path

from atlas.core.models import ScenarioRunResult


DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parents[2] / "outputs"


def save_result(
    result: ScenarioRunResult,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
) -> Path:
    """Persist a scenario run result as JSON."""

    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    result_path = destination / f"{result.scenario_id}.json"
    result_path.write_text(
        json.dumps(result.model_dump(mode="json"), indent=2) + "\n",
        encoding="utf-8",
    )
    return result_path
