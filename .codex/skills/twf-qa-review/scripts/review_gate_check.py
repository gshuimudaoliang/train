from __future__ import annotations

import argparse
from pathlib import Path

from _common import CheckResult, detect_build_signals, extract_section_items, find_repo_root, module_doc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check PR Review / CI readiness gates for a module.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))

    test_result = module_doc(root, args.module, "TEST_RESULT_SUMMARY.md")
    pretest = module_doc(root, args.module, "PRETEST_CHECKLIST.md")
    status_doc = module_doc(root, args.module, "STATUS_AND_GATE_CHECKLIST.md")
    build_signals = detect_build_signals(test_result) if test_result.exists() else {}
    remaining_gates = extract_section_items(pretest, "## 3. 当前剩余门禁")

    checks = [
        CheckResult("test-result-summary-exists", test_result.exists(), "TEST_RESULT_SUMMARY.md should exist"),
        CheckResult("pretest-checklist-exists", pretest.exists(), "PRETEST_CHECKLIST.md should exist"),
        CheckResult("status-checklist-exists", status_doc.exists(), "STATUS_AND_GATE_CHECKLIST.md should exist"),
        CheckResult(
            "backend-build-pass-signal",
            build_signals.get("backend-build-pass", False),
            "TEST_RESULT_SUMMARY.md should record backend build pass",
        ),
        CheckResult(
            "frontend-build-pass-signal",
            build_signals.get("frontend-build-pass", False),
            "TEST_RESULT_SUMMARY.md should record frontend build pass",
        ),
        CheckResult(
            "no-open-pretest-gates",
            len(remaining_gates) == 0,
            "PRETEST_CHECKLIST.md should not contain remaining gates before PR Review / CI",
        ),
    ]

    print(f"Module: {args.module}")
    for check in checks:
        status = "PASS" if check.ok else "FAIL"
        print(f"- [{status}] {check.name}: {check.detail}")
    if remaining_gates:
        print("Open gates:")
        for item in remaining_gates:
            print(f"- {item}")

    failed = [check for check in checks if not check.ok]
    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

