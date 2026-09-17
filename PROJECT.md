# IS 218 Calculator — Instructor Demonstration

Author: kaw393939 (instructor demonstration)

This is the completed reference on `demo-complete`. It demonstrates a reproducible
Python calculator package with addition, subtraction, student-style tests, and CI.
Students fork only the official `main` branch and write their own implementation
and tests. This example is not a student submission.

## Why use an environment?

The virtual environment keeps project dependencies separate from other projects.
We commit `requirements.txt` so another developer can install those dependencies;
we ignore `.venv` because each machine creates its own environment.

## Set up a fresh clone

Use Python 3.13 to match GitHub Actions. For the demonstration, clone the completed
branch with SSH:

```bash
git clone --branch demo-complete git@github.com:kaw393939/is218_test1_official.git is218-demo
cd is218-demo
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Then, using the selected environment:

```bash
python -c "import sys; print(sys.executable)"
python -m pip install -r requirements.txt
python -m pytest
python -m pytest tests checks -v
```

The default run reports **6 passed**. The explicit student-plus-acceptance run
reports **12 passed**. If PowerShell blocks activation, use
`.\.venv\Scripts\python.exe` instead of `python`.

## One assertion explained

`test_subtract_negative_result` calls subtraction with `3` and `5`, then checks that
the returned value is `-2`. This detects reversing the arguments or returning the
absolute difference. It checks an observable result instead of merely calling a
function without checking its answer.

## Demonstrated tasks

1. [Set up the project](tasks/01-setup.md)
2. [Implement and test addition](tasks/02-addition.md)
3. [Implement and test subtraction](tasks/03-subtraction.md)
4. [Document and verify delivery](tasks/04-delivery.md)

These links describe the demonstration steps. Students must instead include links
to their four actual GitHub issues in their own PROJECT files. This instructor
reference has step-by-step commits, not a fabricated student issue/merge history.

## Verification

Both workflows are available in [Actions](https://github.com/kaw393939/is218_test1_official/actions).
Select **Assessment Tests** and branch **demo-complete** to inspect the completed
reference. Students submit the successful push run for their own fork's final `main`.
