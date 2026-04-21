from __future__ import annotations

import argparse
from pathlib import Path

from _common import (
    collect_actual_endpoints,
    contract_file,
    controller_files,
    extract_contract_endpoints,
    find_repo_root,
    sql_init_file,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect a lightweight BE validation summary for a TeamWorkFlow module.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    parser.add_argument(
        "--build-status",
        default="unknown",
        choices=["pass", "fail", "unknown"],
        help="Optional external build result to include in the summary",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))

    controllers = controller_files(root, args.module)
    expected = set(extract_contract_endpoints(contract_file(root, args.module)))
    actual_endpoints = collect_actual_endpoints(root, args.module)
    actual = {(item.method, item.path) for item in actual_endpoints}
    secured = [item for item in actual_endpoints if item.protected]
    sql_file = sql_init_file(root, args.module)

    print(f"Module: {args.module}")
    print(f"Controller files: {len(controllers)}")
    print(f"Expected endpoints: {len(expected)}")
    print(f"Actual endpoints: {len(actual_endpoints)}")
    print(f"Secured endpoints: {len(secured)}")
    print(f"SQL init exists: {'yes' if sql_file.exists() else 'no'}")
    print(f"Build status: {args.build_status}")

    if controllers:
        print("Controllers detail:")
        for file in controllers:
            print(f"- {file.relative_to(root).as_posix()}")
    if actual_endpoints:
        print("Endpoint detail:")
        for item in sorted(actual_endpoints, key=lambda value: (value.method, value.path)):
            status = "secured" if item.protected else "unsecured"
            print(f"- {item.method} {item.path} ({status})")

    missing = expected - actual
    extra = actual - expected
    failed = False
    if not controllers or not actual_endpoints:
        failed = True
    if missing or extra:
        failed = True
    if len(secured) != len(actual_endpoints):
        failed = True
    if not sql_file.exists():
        failed = True
    if args.build_status == "fail":
        failed = True

    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
