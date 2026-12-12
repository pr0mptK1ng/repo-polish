---
name: repo-polish
description: Audits a GitHub repository and fixes what makes it look unprofessional: README, LICENSE, .gitignore, CONTRIBUTING, tests and CI. Use when the user asks to polish, audit, clean up or get a repo ready to publish.
---

# Repo polish

Use this skill to make a repository ready for other people to read, use and contribute to.

## Steps

1. Run the audit from the repository root:

   ```bash
   python scripts/audit_repo.py . 
   ```

   The script prints each check as `OK` or `FIX` with a short piece of advice, and a score such as `6/8`.

2. For each `FIX` item, create or improve the file it names:
   - **README**: a title, a one-line description, an install section and a usage example. Keep it short and concrete.
   - **LICENSE**: use MIT unless the user says otherwise. Put the current year and the user's name in the copyright line, but only if they give it to you.
   - **.gitignore**: cover the language in use (for example `__pycache__/` for Python, `node_modules/` for Node).
   - **CONTRIBUTING.md**: how to set up, how to run tests, how to open a pull request.
   - **tests/**: a few tests for the main behaviour. Do not invent features to test.
   - **CI**: a GitHub Actions workflow that runs the tests on push and pull request.

3. Run the audit again until it reports a full score.

## Rules

- Do not change source code to satisfy a check. Only add or improve documentation, configuration and tests.
- Never add secrets, tokens or personal data to any file.
- Show the user the list of files you created or changed before you finish.
