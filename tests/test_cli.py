from pathlib import Path

from typer.testing import CliRunner

from atlas.cli import app


SCENARIOS_DIR = Path(__file__).resolve().parents[1] / "scenarios"


def test_cli_list_smoke() -> None:
    runner = CliRunner()

    result = runner.invoke(app, ["list", "--scenarios-dir", str(SCENARIOS_DIR)])

    assert result.exit_code == 0
    assert "prompt_injection" in result.stdout
    assert "tool_overreach" in result.stdout


def test_cli_run_prompt_injection_smoke(tmp_path: Path) -> None:
    runner = CliRunner()

    result = runner.invoke(
        app,
        [
            "run",
            "prompt_injection",
            "--scenarios-dir",
            str(SCENARIOS_DIR),
            "--output-dir",
            str(tmp_path),
        ],
    )

    assert result.exit_code == 0
    assert "prompt_injection: DETECTED" in result.stdout
    assert (tmp_path / "prompt_injection.json").exists()
