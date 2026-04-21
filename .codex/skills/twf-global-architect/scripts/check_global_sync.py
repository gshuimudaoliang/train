from __future__ import annotations

import argparse
from pathlib import Path

from _common import (
    CheckResult,
    extract_architecture_modules,
    extract_data_contract_modules,
    extract_data_contract_stage_codes,
    extract_prototype_modules,
    find_repo_root,
    global_prototype_frozen,
    prototype_shared_core_files,
)


EXPECTED_STAGE_CODES = [
    "analyze",
    "decompose",
    "prototype",
    "data_contract",
    "contract",
    "spec",
    "design",
    "plan",
    "implement",
    "test",
    "done",
]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check high-value sync signals across TeamWorkFlow global documents.",
    )
    parser.add_argument(
        "--mode",
        default="summary",
        choices=["summary", "data-contract-ready", "prototype-code-ready"],
        help="Choose which gate set to evaluate",
    )
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))

    architecture_modules = extract_architecture_modules(root / "specs/ARCHITECTURE.md")
    prototype_modules = extract_prototype_modules(root / "specs/PROTOTYPE_GLOBAL.md")
    data_contract_modules = extract_data_contract_modules(root / "specs/DATA_CONTRACT_GLOBAL.md")
    stage_codes = extract_data_contract_stage_codes(root / "specs/DATA_CONTRACT_GLOBAL.md")
    shared_core = prototype_shared_core_files(root)

    checks = [
        CheckResult("architecture-modules-present", len(architecture_modules) > 0, "ARCHITECTURE.md should expose module ids"),
        CheckResult(
            "prototype-modules-match-architecture",
            set(prototype_modules) == set(architecture_modules),
            "PROTOTYPE_GLOBAL.md module routes should match ARCHITECTURE.md module ids",
        ),
        CheckResult(
            "data-contract-modules-match-architecture",
            set(data_contract_modules) == set(architecture_modules),
            "DATA_CONTRACT_GLOBAL.md module codes should match ARCHITECTURE.md module ids",
        ),
        CheckResult(
            "stage-codes-match-11-stage-board",
            stage_codes == EXPECTED_STAGE_CODES,
            "DATA_CONTRACT_GLOBAL.md stage codes should match the canonical 11-stage sequence",
        ),
        CheckResult(
            "global-prototype-frozen-signal",
            global_prototype_frozen(root / "specs/PROTOTYPE_GLOBAL.md"),
            "PROTOTYPE_GLOBAL.md should contain 全局系统原型骨架-已冻结 when frozen",
        ),
    ]

    if args.mode == "data-contract-ready":
        checks.append(
            CheckResult(
                "prototype-frozen-before-data-contract",
                global_prototype_frozen(root / "specs/PROTOTYPE_GLOBAL.md"),
                "Global prototype should be frozen before /data-contract global",
            )
        )
    if args.mode == "prototype-code-ready":
        checks.append(
            CheckResult(
                "shared-core-files-present",
                len(shared_core) >= 5,
                "prototypes/shared/ should contain core shell files before relying on global prototype code",
            )
        )

    print(f"Mode: {args.mode}")
    print(f"Architecture modules: {len(architecture_modules)} -> {', '.join(architecture_modules)}")
    print(f"Prototype modules: {len(prototype_modules)} -> {', '.join(prototype_modules)}")
    print(f"Data-contract modules: {len(data_contract_modules)} -> {', '.join(data_contract_modules)}")
    print(f"Stage codes: {', '.join(stage_codes)}")
    print(f"Shared core files present: {', '.join(shared_core) if shared_core else '(none)'}")
    for check in checks:
        status = "PASS" if check.ok else "FAIL"
        print(f"- [{status}] {check.name}: {check.detail}")

    failed = [check for check in checks if not check.ok]
    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
