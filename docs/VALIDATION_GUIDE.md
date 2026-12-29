# Public validation guide

This guide covers only the standalone synthetic demonstration in this repository. It does not validate any private ICMIMB implementation.

## Environment

Python 3.12 is preferred. The evaluator itself uses only the Python standard library; `pytest` is needed for the public test suite.

```powershell
$env:ICMIMB_ENV = Join-Path $env:TEMP 'icmimb-teaser-venv'
python -m venv $env:ICMIMB_ENV
& "$env:ICMIMB_ENV\Scripts\Activate.ps1"
python -m pip install pytest==9.2.0
```

On Unix-like systems, use a temporary environment outside the repository:

```text
python -m venv /tmp/icmimb-teaser-venv
source /tmp/icmimb-teaser-venv/bin/activate
python -m pip install pytest==9.2.0
```

Keep the environment outside the repository because the supplied verifier hashes Python files under the repository tree.

## Run the campaign

Run these commands from the repository root:

```text
python -m pytest -q
python -m teaser.verify --iterations 500
python -m teaser.mutation_check
```

The verifier checks SHA-256 digests of `fixtures/cases.json` and `fixtures/expected.json` against the separately stored `fixtures/SHA256SUMS.json`, loads the frozen expected outputs, executes the evaluator, and compares actual output with expected output. It writes the actual comparison, source digests, environment, UTC timestamp, and local latency measurements to `results/latest.json`. A fixture mismatch or actual-versus-expected mismatch causes a nonzero exit.

The mutation check compares three deliberately defective toy variants against the same frozen expected outputs. A surviving mutation causes a nonzero exit. `pytest` also checks the frozen cases and ordering behavior.

Do not regenerate, reformat, or update expected outputs to make a run pass. Preserve failing output and error traces when investigating. Report the Python version, OS, command, UTC run time, case IDs, fixture/archive digests, and errors with any reproduction.

## Evidence boundaries

Passing checks establish only that this public simulator and these synthetic fixtures behaved as recorded on the execution environment. They do not establish independent reproduction, production fitness, security, or correctness of private technology. See `BENCHMARK_METHODOLOGY.md` for limits on timing interpretation.
