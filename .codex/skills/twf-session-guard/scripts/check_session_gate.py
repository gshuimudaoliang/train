from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import (
    CheckResult,
    STAGE_SPECS,
    contract_locked,
    find_repo_root,
    global_prototype_frozen,
    module_prototype_frozen,
    normalize_stage,
    prototype_review_frozen,
    rel,
    role_matches,
    stage_required_docs,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the minimum TeamWorkFlow session gate checks for a stage.",
    )
    parser.add_argument("--stage", required=True, help="Stage name")
    parser.add_argument("--role", required=True, help="Role, such as Architect or FE-mod-001")
    parser.add_argument("--module", help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def check_required_docs(repo_root: Path, stage: str, module: str | None) -> CheckResult:
    docs = stage_required_docs(stage, module)
    missing = [doc for doc in docs if not (repo_root / doc).exists()]
    if missing:
        joined = ", ".join(rel(repo_root / doc, repo_root) for doc in missing)
        return CheckResult("required-docs", False, f"Missing: {joined}")
    return CheckResult("required-docs", True, "All minimum required documents exist")


def stage_gate_checks(repo_root: Path, stage: str, module: str | None) -> list[CheckResult]:
    if stage == "data-contract-global":
        return [
            CheckResult(
                "global-prototype-frozen",
                global_prototype_frozen(repo_root),
                "specs/PROTOTYPE_GLOBAL.md must contain 全局系统原型骨架-已冻结",
            ),
        ]
    if stage == "contract":
        assert module is not None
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
        assert module is not None
        return [
            CheckResult(
                "contract-locked",
                contract_locked(repo_root, module),
                f"specs/modules/{module}/CONTRACT.md must contain 模块 CONTRACT-已锁定",
            ),
        ]
    if stage == "plan":
        assert module is not None
        design_path = repo_root / f"specs/modules/{module}/DESIGN.md"
        return [
            CheckResult(
                "design-exists",
                design_path.exists(),
                f"{rel(design_path, repo_root)} must exist before /plan",
            ),
        ]
    return []


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in STAGE_SPECS:
        print(f"FAIL unknown stage: {args.stage}", file=sys.stderr)
        return 2

    spec = STAGE_SPECS[stage]
    if spec["scope"] == "module" and not args.module:
        print(f"FAIL stage {stage} requires --module", file=sys.stderr)
        return 2

    repo_root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    module = args.module

    checks = [
        CheckResult(
            "role-match",
            role_matches(args.role, spec["roles"], module),
            f"Allowed roles: {', '.join(spec['roles'])}",
        ),
        check_required_docs(repo_root, stage, module),
    ]
    checks.extend(stage_gate_checks(repo_root, stage, module))

    print(f"Stage: {stage}")
    print(f"Role: {args.role}")
    if module:
        print(f"Module: {module}")
    for check in checks:
        status = "PASS" if check.ok else "FAIL"
        print(f"- [{status}] {check.name}: {check.detail}")

    failed = [check for check in checks if not check.ok]
    if failed:
        print(f"Decision: FAIL ({len(failed)} gate(s) blocked)")
        return 1

    print("Decision: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

