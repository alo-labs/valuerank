# Shellmode's bench

Does a Shellmode change make Pi cheaper on real tasks without solving fewer of them? Each run pairs the working tree against a git ref, or stock Pi, on the same tasks. The harness, its prerequisites and every command it shares with other packages are in [bench/README.md](../../../bench/README.md).

This dir holds Shellmode's part:

- `suite.toml`: SWE-rebench, ShellBench, AutomationBench and Terminal-Bench, with each source's candidates, confirm rule and freeze quota.
- `pi_shellmode.py`: Shellmode's arm declares only `bash` and reaches every other tool, task MCP tools included, through the `shellmode` command. `dry` checks that the arm lists each task MCP server's tools among its commands.
- `frozen.json`: the tasks `freeze` picked for the `dev`, `heldout` and `long` splits. `confirm.json`: the confirm tasks `pin` wrote.
- `preregistration.md`: the template every A/B fills in first.
- `tests/`: the tests of the above, and the committed reports the harness must still reproduce.

## Commands

Run every command from the repo root as `uv run --project bench bench pi-shellmode <command>`. Each line below is the part after `bench`:

```sh
pi-shellmode fetch                      # ShellBench and AutomationBench task dirs
pi-shellmode oracle swe-rebench         # each task's reference solution passes (no model calls)
pi-shellmode oracle shellbench          # the judge is off, so this checks only that each reference solution runs
pi-shellmode oracle automationbench
pi-shellmode oracle terminal-bench
pi-shellmode dry --baseline main        # each arm against a local stub with a fake token (no model calls)
pi-shellmode calibrate --baseline main --model claude-sonnet-5-5   # prints the run count and time; add --yes to start
pi-shellmode freeze <calibration>       # keeps each source's quota in suite.toml, most reliably solved first, in frozen.json
pi-shellmode pin                        # pins the confirm tasks (no model run chose them) in confirm.json
pi-shellmode ab --frozen extensions/pi-shellmode/bench/confirm.json --split confirm --baseline pi:default --model claude-opus-5-5 --prereg <file>
pi-shellmode ab --baseline codemode=pi:codemode default=pi:default --model claude-sonnet-5-5 --split heldout --prereg <file>
pi-shellmode ab --baseline main --model claude-sonnet-5-5 --split heldout --tool-schemas plain --prereg <file>
pi-shellmode report --out <name>        # runs.jsonl and report.md, copied to results/<name>
pi-shellmode probe cap-tail --arms exp/cap-tail pi:default --tasks swe-rebench:apache__hugegraph-3037 swe-rebench:HKUDS__nanobot-4129 --reps 2 --model claude-opus-5-5 --reference confirm-opus-5-5-stock-pi-1-10 --yes
```

## Splits

- `dev`: for iterating. A dev win only earns a held-out run.
- `heldout`: 8 tasks each from SWE-rebench, ShellBench and AutomationBench. A win counts only here.
- `long`: two Terminal-Bench tasks of 1.5 to 5 expert hours.
- `confirm`: tasks no model run chose, by each source's confirm rule, pinned in `confirm.json`. A README claim counts only here.

## Rules

On top of the harness's rules:

- A win counts only on the held-out split, and a README claim only on the confirm split.
- The report judges all tasks, then each source alone. The pre-registration names the source the rule applies to and the ones that only guard against harm. By default all are primary, so every task counts. A change only a `shellmode` call can reach registers AutomationBench as primary, since only its tasks call it.

## Results

Shellmode commits no results on main. The four Pi 1.10.0 confirm experiments stay in history, in the parent of 89b2286. `tests/fixtures/reports/` keeps three earlier reports with their `runs.jsonl`, and the tests check that the harness still renders each one as committed, besides its per-source tables.

Before the grading fix in `bench/pi_bench/grading.py`, a stale test report could be graded with the verifier's. Opus Shellmode runs 1 and 2 of `apache__hugegraph-3037` in `confirm-opus-5-5-stock-pi-1-10` graded no test for that reason and count as unsolved.
