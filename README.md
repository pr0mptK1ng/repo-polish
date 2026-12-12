# repo-polish

A Claude Code skill that audits a GitHub repository and fixes what makes it look unprofessional: README, LICENSE, `.gitignore`, CONTRIBUTING, tests and CI.

<!-- Demo: add a GIF of the audit going from 3/8 to 8/8 -->

## Install

Copy the folder into your skills directory:

```bash
git clone https://github.com/<your-user>/repo-polish.git
cp -r repo-polish ~/.claude/skills/
```

On Windows PowerShell:

```powershell
git clone https://github.com/<your-user>/repo-polish.git
Copy-Item -Recurse repo-polish "$env:USERPROFILE\.claude\skills\"
```

## Use

In Claude Code, inside any repository, ask:

> Polish this repo and get it ready to publish.

You can also run the audit on its own:

```bash
python scripts/audit_repo.py .            # human-readable report
python scripts/audit_repo.py . --json     # machine-readable
```

The script exits with `0` when every check passes, so you can use it in CI too.

## Development

```bash
pip install pytest
pytest
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). New checks are welcome, as long as each one is simple and explains how to fix it.

## License

[MIT](LICENSE)
