from __future__ import annotations

import argparse
from pathlib import Path

from _common import find_prototype_import_violations, find_repo_root


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether frontend production code imports prototypes.",
    )
    parser.add_argument(
        "--target",
        default="jp-ui/src",
        help="Path to scan relative to repo root or absolute path",
    )
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    target = Path(args.target)
    if not target.is_absolute():
        target = root / target

    violations = find_prototype_import_violations(target)
    print(f"Target: {target}")
    if violations:
        for rel, line_no, line in violations:
            print(f"- [FAIL] {rel}:{line_no} -> {line}")
        print(f"Decision: FAIL ({len(violations)} violation(s))")
        return 1

    print("Decision: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

