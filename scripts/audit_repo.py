"""Audit a repository for the files and signals that make it look professional.

Usage:
    python audit_repo.py [path] [--json]

Exits with 0 when every check passes, 1 otherwise, so it can run in CI.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

MIN_README_CHARS = 300


@dataclass(frozen=True)
class Check:
    name: str
    passed: bool
    advice: str


def _has_any(root: Path, *candidates: str) -> bool:
    return any((root / candidate).exists() for candidate in candidates)


def _readme_checks(root: Path) -> list[Check]:
    readme = next((root / n for n in ("README.md", "readme.md", "README.MD") if (root / n).is_file()), None)
    if readme is None:
        return [Check("README exists", False, "Add a README.md that says what the project does in one line.")]
    text = readme.read_text(encoding="utf-8", errors="replace")
    lines = [line for line in text.splitlines() if line.strip()]
    return [
        Check("README exists", True, ""),
        Check(
            "README has a title",
            any(line.startswith("# ") for line in lines),
            "Start the README with a '# Project name' heading.",
        ),
        Check(
            f"README has at least {MIN_README_CHARS} characters",
            len(text) >= MIN_README_CHARS,
            "Explain what it does, how to install it and how to use it.",
        ),
        Check(
            "README has install or usage section",
            any(word in text.lower() for word in ("install", "usage", "quick start", "getting started")),
            "Add an 'Install' or 'Usage' section with copy-paste commands.",
        ),
    ]


def audit(root: Path) -> list[Check]:
    """Run every check against the repository at `root`."""
    checks = _readme_checks(root)
    checks += [
        Check(
            "LICENSE exists",
            _has_any(root, "LICENSE", "LICENSE.md", "LICENSE.txt"),
            "Add a LICENSE file. MIT is a good default for open source.",
        ),
        Check(
            ".gitignore exists",
            (root / ".gitignore").is_file(),
            "Add a .gitignore so build files and secrets stay out of git.",
        ),
        Check(
            "CONTRIBUTING guide exists",
            _has_any(root, "CONTRIBUTING.md", ".github/CONTRIBUTING.md"),
            "Add CONTRIBUTING.md so new contributors know how to help.",
        ),
        Check(
            "Automated tests folder exists",
            _has_any(root, "tests", "test"),
            "Add a tests/ folder. Even three basic tests build trust.",
        ),
        Check(
            "CI workflow exists",
            (root / ".github" / "workflows").is_dir() and any((root / ".github" / "workflows").glob("*.yml")),
            "Add a GitHub Actions workflow that runs the tests on each push.",
        ),
    ]
    return checks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", nargs="?", default=".", help="Repository folder to audit")
    parser.add_argument("--json", action="store_true", help="Print the results as JSON")
    args = parser.parse_args(argv)

    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Not a folder: {root}", file=sys.stderr)
        return 2

    checks = audit(root)
    passed = sum(check.passed for check in checks)

    if args.json:
        print(json.dumps({"score": passed, "total": len(checks), "checks": [asdict(c) for c in checks]}, indent=2))
    else:
        for check in checks:
            mark = "OK " if check.passed else "FIX"
            print(f"[{mark}] {check.name}")
            if not check.passed:
                print(f"      -> {check.advice}")
        print(f"\nScore: {passed}/{len(checks)}")

    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
