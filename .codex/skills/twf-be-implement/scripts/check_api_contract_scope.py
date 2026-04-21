from __future__ import annotations

import argparse
from pathlib import Path

from _common import collect_actual_endpoints, contract_file, extract_contract_endpoints, find_repo_root


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether backend controller endpoints match the locked contract.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))

    expected = set(extract_contract_endpoints(contract_file(root, args.module)))
    actual_endpoints = collect_actual_endpoints(root, args.module)
    actual = {(item.method, item.path) for item in actual_endpoints}

    missing = sorted(expected - actual)
    extra = sorted(actual - expected)

    print(f"Module: {args.module}")
    print("Expected endpoints:")
    for method, path in sorted(expected):
        print(f"- {method} {path}")
    print("Actual endpoints:")
    for item in sorted(actual_endpoints, key=lambda value: (value.method, value.path)):
        print(f"- {item.method} {item.path} [{item.source_file}:{item.line_no}]")

    if missing:
        print("Missing endpoints:")
        for method, path in missing:
            print(f"- {method} {path}")
    if extra:
        print("Extra endpoints:")
        for method, path in extra:
            print(f"- {method} {path}")

    failed = bool(missing or extra or not expected or not actual_endpoints)
    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

