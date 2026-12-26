# Interview Lab · Python

Practice with a single Python script and standard-library tests. The starter test captures the output of the entry point.

## Start

Use Python 3.14. From the repository root in PowerShell, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe main.py
```

On macOS or Linux, use `python3 -m venv .venv` and substitute `.venv/bin/python` for the interpreter below. No package installation is required.

## Verify

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q main.py tests
```

Start with [the smoke test](tests/test_main.py). Replace the readiness check when the task changes the behavior it covers.

## Start a task

Check `git status --short`. With a clean working tree, run `git switch -c task/my-exercise main` using a unique name. Keep `main` as the starter and keep each attempt on its own branch.

Add the prompt, success criteria and later the review to this README on the task branch. Preserve the setup commands. Keep confidential prompts and personal feedback local.
