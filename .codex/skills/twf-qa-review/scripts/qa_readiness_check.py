from __future__ import annotations

import argparse
from pathlib import Path

from _common import CheckResult, detect_build_signals, find_repo_root, module_doc, module_slug


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether a module is ready to enter or continue QA closure work.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    slug = module_slug(args.module)
    summary = module_doc(root, args.module, "TEST_RESULT_SUMMARY.md")

    checks = [
        CheckResult("requirements-exists", module_doc(root, args.module, "REQUIREMENTS.md").exists(), "REQUIREMENTS.md must exist"),
        CheckResult("contract-exists", module_doc(root, args.module, "CONTRACT.md").exists(), "CONTRACT.md must exist"),
        CheckResult("design-exists", module_doc(root, args.module, "DESIGN.md").exists(), "DESIGN.md must exist"),
        CheckResult("tasks-exists", module_doc(root, args.module, "TASKS.md").exists(), "TASKS.md must exist"),
        CheckResult(
            "frontend-impl-exists",
            (root / "jp-ui" / "src" / "views" / "modules" / "teamworkflow" / slug).exists(),
            "frontend implementation directory should exist",
        ),
        CheckResult(
            "backend-impl-exists",
            (root / "jp-console" / "jeeplus-module" / "teamworkflow" / f"teamworkflow-{args.module}-auth").exists(),
            "backend implementation directory should exist",
        ),
        CheckResult(
            "test-cases-exists",
            module_doc(root, args.module, "TEST_CASES.md").exists(),
            "TEST_CASES.md should exist before QA closure",
        ),
    ]

    signals = detect_build_signals(summary) if summary.exists() else {}
    if signals:
        checks.append(CheckResult("backend-build-pass-signal", signals["backend-build-pass"], "TEST_RESULT_SUMMARY.md should record backend build pass"))
        checks.append(CheckResult("frontend-build-pass-signal", signals["frontend-build-pass"], "TEST_RESULT_SUMMARY.md should record frontend build pass"))

    print(f"Module: {args.module}")
    for check in checks:
        status = "PASS" if check.ok else "FAIL"
        print(f"- [{status}] {check.name}: {check.detail}")

    failed = [check for check in checks if not check.ok]
    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

