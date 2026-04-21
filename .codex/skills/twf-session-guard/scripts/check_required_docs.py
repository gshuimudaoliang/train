from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import STAGE_SPECS, find_repo_root, normalize_stage, rel, stage_required_docs


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether the minimum required documents exist for a TeamWorkFlow stage.",
    )
    parser.add_argument("--stage", required=True, help="Stage name, such as spec or contract")
    parser.add_argument("--module", help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in STAGE_SPECS:
        print(f"FAIL unknown stage: {args.stage}", file=sys.stderr)
        return 2

    repo_root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    spec = STAGE_SPECS[stage]
    if spec["scope"] == "module" and not args.module:
        print(f"FAIL stage {stage} requires --module", file=sys.stderr)
        return 2

    docs = stage_required_docs(stage, args.module)
    missing = [doc for doc in docs if not (repo_root / doc).exists()]

    print(f"Stage: {stage}")
    print(f"Scope: {spec['scope']}")
    if args.module:
        print(f"Module: {args.module}")
    print("Required documents:")
    for doc in docs:
        status = "PASS" if (repo_root / doc).exists() else "FAIL"
        print(f"- [{status}] {rel(repo_root / doc, repo_root)}")

    if missing:
        print(f"Decision: FAIL ({len(missing)} missing)")
        return 1

    print("Decision: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

