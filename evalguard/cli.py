"""Run the offline evaluation and CI regression gate."""

import argparse
import json
from pathlib import Path

from .core import run


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=root / "data/cases.json")
    parser.add_argument("--baseline", type=Path, default=root / "data/baseline.json")
    parser.add_argument("--candidate", type=Path, default=root / "data/candidate.json")
    parser.add_argument("--output", type=Path, default=root / "results")
    args = parser.parse_args()
    result = run(args.cases, args.baseline, args.candidate, args.output)
    print(json.dumps({key: result[key] for key in ("new_regressions", "fixed", "gate_passed")}, indent=2))
    if not result["gate_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
