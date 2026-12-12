import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_repo.py"


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


def test_json_output_has_score_and_checks(tmp_path):
    result = _run(str(tmp_path), "--json")
    data = json.loads(result.stdout)
    assert data["total"] == 6
    assert data["score"] == 0
    assert all({"name", "passed", "advice"} <= set(check) for check in data["checks"])


def test_exit_code_is_zero_only_when_everything_passes(tmp_path):
    assert _run(str(tmp_path)).returncode == 1


def test_missing_folder_exits_with_2(tmp_path):
    assert _run(str(tmp_path / "missing")).returncode == 2
