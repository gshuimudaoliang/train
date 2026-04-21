from __future__ import annotations

import argparse
from pathlib import Path

from _common import collect_actual_endpoints, find_repo_root


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether backend endpoints are protected by auth or permission annotations.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    endpoints = collect_actual_endpoints(root, args.module)

    print(f"Module: {args.module}")
    for item in endpoints:
        status = "PASS" if item.protected else "FAIL"
        detail = ", ".join(item.security_annotations) if item.security_annotations else "missing security annotation"
        print(f"- [{status}] {item.method} {item.path} [{item.source_file}:{item.line_no}] -> {detail}")

    unsecured = [item for item in endpoints if not item.protected]
    failed = bool(unsecured or not endpoints)
    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

