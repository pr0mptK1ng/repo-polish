import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from audit_repo import audit, main  # noqa: E402


def _names_failing(root: Path) -> set[str]:
    return {check.name for check in audit(root) if not check.passed}


def test_empty_folder_fails_everything(tmp_path):
    assert "README exists" in _names_failing(tmp_path)
    assert "LICENSE exists" in _names_failing(tmp_path)
    assert len(_names_failing(tmp_path)) == 6


def test_fully_prepared_repo_passes(tmp_path):
    (tmp_path / "README.md").write_text(
        "# Demo\n\n## Install\n" + "Explanation of the project. " * 20,
        encoding="utf-8",
    )
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    (tmp_path / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
    (tmp_path / "CONTRIBUTING.md").write_text("Help welcome", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    (workflows / "ci.yml").write_text("name: CI", encoding="utf-8")
    assert _names_failing(tmp_path) == set()


def test_short_readme_is_flagged(tmp_path):
    (tmp_path / "README.md").write_text("# Hi", encoding="utf-8")
    failing = _names_failing(tmp_path)
    assert "README has at least 300 characters" in failing
    assert "README has install or usage section" in failing


def test_main_returns_nonzero_when_checks_fail(tmp_path, capsys):
    assert main([str(tmp_path)]) == 1
    assert "Score:" in capsys.readouterr().out


def test_main_rejects_missing_folder(tmp_path):
    assert main([str(tmp_path / "nope")]) == 2
