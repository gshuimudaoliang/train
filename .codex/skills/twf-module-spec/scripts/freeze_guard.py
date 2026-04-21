from __future__ import annotations

import argparse
from pathlib import Path

from _common import (
    CheckResult,
    contract_locked,
    find_repo_root,
    global_prototype_frozen,
    module_doc,
    module_prototype_frozen,
    prototype_review_frozen,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check prototype freeze and contract lock signals for a module.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument(
        "--for-stage",
        default="summary",
        choices=["summary", "contract", "design", "plan"],
        help="Choose which gate set to validate",
    )
    parser.add_argument("--root", help="Repo root override")
    return parser


def stage_checks(repo_root: Path, module: str, stage: str) -> list[CheckResult]:
    if stage == "contract":
        return [
            CheckResult(
                "global-prototype-frozen",
                global_prototype_frozen(repo_root),
                "specs/PROTOTYPE_GLOBAL.md must contain 全局系统原型骨架-已冻结",
            ),
            CheckResult(
                "module-prototype-frozen",
                module_prototype_frozen(repo_root, module),
                f"specs/modules/{module}/PROTOTYPE.md must contain 模块系统原型骨架-已冻结",
            ),
            CheckResult(
                "prototype-review-frozen",
                prototype_review_frozen(repo_root, module),
                f"specs/PROTOTYPE_REVIEW.md must mark {module} as 已冻结",
            ),
        ]
    if stage == "design":
        return [
            CheckResult(
                "contract-locked",
                contract_locked(repo_root, module),
                f"specs/modules/{module}/CONTRACT.md must contain 模块 CONTRACT-已锁定",
            ),
        ]
    if stage == "plan":
        design_path = module_doc(repo_root, module, "DESIGN.md")
        return [
            CheckResult(
                "design-exists",
                design_path.exists(),
                f"{design_path.relative_to(repo_root).as_posix()} must exist before /plan",
            ),
        ]
    return stage_checks(repo_root, module, "contract") + stage_checks(repo_root, module, "design")


def main() -> int:
    args = build_parser().parse_args()
    repo_root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    checks = stage_checks(repo_root, args.module, args.for_stage)

    print(f"Module: {args.module}")
    print(f"Gate set: {args.for_stage}")
    for check in checks:
        status = "PASS" if check.ok else "FAIL"
        print(f"- [{status}] {check.name}: {check.detail}")

    failed = [check for check in checks if not check.ok]
    if failed:
        print(f"Decision: FAIL ({len(failed)} missing gate(s))")
        return 1

    print("Decision: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

