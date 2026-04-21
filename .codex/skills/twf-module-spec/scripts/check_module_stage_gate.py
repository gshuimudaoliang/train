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
    normalize_stage,
    prototype_review_frozen,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check stage entry gates for twf-module-spec.",
    )
    parser.add_argument("--stage", required=True, help="spec, prototype, prototype-code, contract, design, or plan")
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def stage_checks(root: Path, module: str, stage: str) -> list[CheckResult]:
    requirements = module_doc(root, module, "REQUIREMENTS.md")
    prototype = module_doc(root, module, "PROTOTYPE.md")
    contract = module_doc(root, module, "CONTRACT.md")
    design = module_doc(root, module, "DESIGN.md")

    if stage == "spec":
        return [
            CheckResult("global-docs-ready", (root / "specs/ARCHITECTURE.md").exists(), "specs/ARCHITECTURE.md must exist"),
            CheckResult("prototype-global-ready", (root / "specs/PROTOTYPE_GLOBAL.md").exists(), "specs/PROTOTYPE_GLOBAL.md must exist"),
            CheckResult("data-contract-global-ready", (root / "specs/DATA_CONTRACT_GLOBAL.md").exists(), "specs/DATA_CONTRACT_GLOBAL.md must exist"),
        ]
    if stage == "prototype":
        return [
            CheckResult("requirements-exists", requirements.exists(), f"{requirements.relative_to(root).as_posix()} must exist"),
        ]
    if stage == "prototype-code":
        return [
            CheckResult("prototype-exists", prototype.exists(), f"{prototype.relative_to(root).as_posix()} must exist"),
        ]
    if stage == "contract":
        return [
            CheckResult("requirements-exists", requirements.exists(), f"{requirements.relative_to(root).as_posix()} must exist"),
            CheckResult("prototype-exists", prototype.exists(), f"{prototype.relative_to(root).as_posix()} must exist"),
            CheckResult("global-prototype-frozen", global_prototype_frozen(root), "specs/PROTOTYPE_GLOBAL.md must be frozen"),
            CheckResult("module-prototype-frozen", module_prototype_frozen(root, module), f"{prototype.relative_to(root).as_posix()} must be frozen"),
            CheckResult("prototype-review-frozen", prototype_review_frozen(root, module), f"specs/PROTOTYPE_REVIEW.md must mark {module} as 已冻结"),
        ]
    if stage == "design":
        return [
            CheckResult("contract-exists", contract.exists(), f"{contract.relative_to(root).as_posix()} must exist"),
            CheckResult("contract-locked", contract_locked(root, module), f"{contract.relative_to(root).as_posix()} must be locked"),
        ]
    if stage == "plan":
        return [
            CheckResult("design-exists", design.exists(), f"{design.relative_to(root).as_posix()} must exist"),
            CheckResult("contract-exists", contract.exists(), f"{contract.relative_to(root).as_posix()} must exist"),
        ]
    raise ValueError(f"Unsupported stage: {stage}")


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in {"spec", "prototype", "prototype-code", "contract", "design", "plan"}:
        raise SystemExit(f"Unsupported stage: {args.stage}")

    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    checks = stage_checks(root, args.module, stage)

    print(f"Module: {args.module}")
    print(f"Stage: {stage}")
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

