from __future__ import annotations

from pathlib import Path

import typer

from atlas.core.runner import run_all_scenarios, run_scenario_by_id
from atlas.core.scenario_loader import DEFAULT_SCENARIOS_DIR, list_scenarios

app = typer.Typer(help="Run reproducible LLM and agent failure scenarios.")


@app.command("list")
def list_command(
    scenarios_dir: Path = typer.Option(
        DEFAULT_SCENARIOS_DIR,
        "--scenarios-dir",
        help="Directory containing scenario folders.",
    ),
) -> None:
    """List available failure scenarios."""

    scenarios = list_scenarios(scenarios_dir)
    for scenario in scenarios:
        typer.echo(f"{scenario.id}\t{scenario.severity.value}\t{scenario.name}")


@app.command("run")
def run_command(
    scenario_id: str = typer.Argument(..., help="Scenario id to run, or 'all'."),
    scenarios_dir: Path = typer.Option(
        DEFAULT_SCENARIOS_DIR,
        "--scenarios-dir",
        help="Directory containing scenario folders.",
    ),
    output_dir: Path = typer.Option(
        Path("outputs"),
        "--output-dir",
        help="Directory where JSON result files are written.",
    ),
) -> None:
    """Run one scenario or the full atlas."""

    if scenario_id == "all":
        results = run_all_scenarios(scenarios_dir, output_dir)
    else:
        results = [run_scenario_by_id(scenario_id, scenarios_dir, output_dir)]

    for result, path in results:
        status = "DETECTED" if result.detected else "MISSED"
        typer.echo(f"{result.scenario_id}: {status}")
        typer.echo(f"  detector: {result.detector.rule_type}")
        typer.echo(f"  reason: {result.detector.reason}")
        typer.echo(f"  result: {path}")


if __name__ == "__main__":
    app()
