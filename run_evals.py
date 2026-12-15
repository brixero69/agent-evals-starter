"""Run every case in cases.json against agent.run and print a report.

Usage: python3 run_evals.py [--min 0.9]
Exit code 1 if the pass rate is below --min, so it can gate a CI job.
"""
import argparse
import json
import sys

from agent import run


def check(actual: dict, expect: dict) -> list:
    """Return a list of mismatches (empty list means the case passed)."""
    return [
        f"{key}: expected {want!r}, got {actual.get(key)!r}"
        for key, want in expect.items()
        if actual.get(key) != want
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default="cases.json")
    parser.add_argument("--min", type=float, default=1.0, help="minimum pass rate")
    args = parser.parse_args()

    with open(args.cases) as f:
        cases = json.load(f)

    passed = 0
    for case in cases:
        problems = check(run(case["input"]), case["expect"])
        if problems:
            print(f"FAIL {case['id']}: " + "; ".join(problems))
        else:
            passed += 1
            print(f"ok   {case['id']}")

    rate = passed / len(cases)
    print(f"\n{passed}/{len(cases)} passed ({rate:.0%}), minimum {args.min:.0%}")
    return 0 if rate >= args.min else 1


if __name__ == "__main__":
    sys.exit(main())
