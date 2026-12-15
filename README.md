# Agent Evals Starter

A tiny eval harness for AI agents. No dependencies, about 50 lines.

By [Brixero](https://brixero.com). It is the code behind pattern 5 of [Agent Patterns](https://github.com/brixero69/agent-patterns): *evals before features*.

## Why

Every prompt change, model change or new tool can break something that worked yesterday. A small set of real cases with expected outcomes, run on every change, catches that before your users do.

## How it works

- `cases.json`: your cases. Each has an `input` and an `expect` (the fields you care about).
- `agent.py`: the agent under test. This one is a keyword router so the repo runs anywhere. Replace `run()` with a call to your real agent.
- `run_evals.py`: runs every case, prints `ok` or `FAIL` with the reason, and exits with code 1 if the pass rate is below `--min`.

## Run it

```
python3 run_evals.py
python3 run_evals.py --min 0.9
```

## Making it useful

- Start with 20-50 real examples from your own work, including the ugly ones.
- Add every production failure as a new case.
- Check the fields that matter (queue, amount, whether a human must approve), not exact wording.
- Run it in CI so a bad change cannot merge.

## License

MIT
