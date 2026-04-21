from __future__ import annotations

import argparse
from pathlib import Path

from _common import detect_build_signals, extract_section_items, find_repo_root, module_doc, module_slug


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect a lightweight validation summary for QA and review handoff.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def count_files(path: Path, pattern: str) -> int:
    if not path.exists():
        return 0
    return len(list(path.rglob(pattern)))


def count_direct_files(path: Path, pattern: str) -> int:
    if not path.exists():
        return 0
    return len(list(path.glob(pattern)))


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    slug = module_slug(args.module)

    test_result = module_doc(root, args.module, "TEST_RESULT_SUMMARY.md")
    pretest = module_doc(root, args.module, "PRETEST_CHECKLIST.md")
    status_doc = module_doc(root, args.module, "STATUS_AND_GATE_CHECKLIST.md")
    fe_dir = root / "jp-ui" / "src" / "views" / "modules" / "teamworkflow" / slug
    api_dir = root / "jp-ui" / "src" / "api" / "teamworkflow" / slug
    be_dir = root / "jp-console" / "jeeplus-module" / "teamworkflow" / f"teamworkflow-{args.module}-auth"

    build_signals = detect_build_signals(test_result) if test_result.exists() else {}
    completed_items = extract_section_items(pretest, "## 2. 已完成项")
    remaining_gates = extract_section_items(pretest, "## 3. 当前剩余门禁")

    print(f"Module: {args.module}")
    print(f"FE pages: {count_direct_files(fe_dir, '*.vue')}")
    print(f"FE components: {count_files(fe_dir / 'components', '*.vue')}")
    print(f"FE services: {count_files(api_dir, '*Service.js')}")
    print(f"BE controllers: {count_files(be_dir, '*Controller.java')}")
    print(f"BE services: {count_files(be_dir, '*Service*.java')}")
    print(f"SQL files: {count_files(root / 'docs' / 'sql' / args.module, '*.sql')}")
    print(f"Completed checklist items: {len(completed_items)}")
    print(f"Remaining gates: {len(remaining_gates)}")
    if build_signals:
        print(f"Backend build pass signal: {build_signals['backend-build-pass']}")
        print(f"Frontend build pass signal: {build_signals['frontend-build-pass']}")
        print(f"Acceptance-ready signal: {build_signals['ready-for-acceptance']}")

    if completed_items:
        print("Completed items detail:")
        for item in completed_items:
            print(f"- {item}")
    if remaining_gates:
        print("Remaining gates detail:")
        for item in remaining_gates:
            print(f"- {item}")

    failed = False
    if not test_result.exists() or not pretest.exists() or not status_doc.exists():
        failed = True
    if not fe_dir.exists() or not be_dir.exists():
        failed = True

    print("Decision: FAIL" if failed else "Decision: PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
