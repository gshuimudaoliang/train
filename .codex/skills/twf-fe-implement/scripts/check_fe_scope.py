from __future__ import annotations

import argparse
from pathlib import Path

from _common import (
    api_dir,
    contract_file,
    extract_contract_pages_and_routes,
    extract_expected_service_files,
    extract_router_entries,
    find_repo_root,
    list_root_page_files,
    list_service_files,
    normalize_name,
    router_file,
    tasks_file,
    view_dir,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Check whether FE implementation stays within frozen scope.",
    )
    parser.add_argument("--module", required=True, help="Module id, such as mod-001")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))

    contract_pages = extract_contract_pages_and_routes(contract_file(root, args.module))
    expected_page_names = {normalize_name(item.name): item for item in contract_pages}
    expected_routes = {item.route for item in contract_pages}
    expected_services = set(extract_expected_service_files(tasks_file(root, args.module), args.module))

    actual_pages = list_root_page_files(view_dir(root, args.module))
    actual_page_names = {normalize_name(name): name for name in actual_pages}
    actual_services = set(list_service_files(api_dir(root, args.module)))
    actual_router_entries = extract_router_entries(router_file(root), args.module)
    actual_routes = set(actual_router_entries.keys())

    missing_pages = sorted(item.name for key, item in expected_page_names.items() if key not in actual_page_names)
    extra_pages = sorted(name for key, name in actual_page_names.items() if key not in expected_page_names)
    missing_routes = sorted(route for route in expected_routes if route not in actual_routes)
    extra_routes = sorted(route for route in actual_routes if route not in expected_routes)
    missing_services = sorted(name for name in expected_services if name not in actual_services)
    extra_services = sorted(name for name in actual_services if name not in expected_services)

    print(f"Module: {args.module}")
    print(f"View dir: {view_dir(root, args.module)}")
    print(f"API dir: {api_dir(root, args.module)}")
    print("Expected pages:")
    for item in contract_pages:
        print(f"- {item.name} -> {item.route}")
    print("Actual page files:")
    for name in actual_pages:
        print(f"- {name}")
    print("Actual router entries:")
    for route, component in sorted(actual_router_entries.items()):
        print(f"- {route} -> {component}")
    print("Actual API service files:")
    for name in sorted(actual_services):
        print(f"- {name}")

    failed = False
    if missing_pages:
        failed = True
        print(f"Missing pages: {', '.join(missing_pages)}")
    if extra_pages:
        failed = True
        print(f"Extra pages: {', '.join(extra_pages)}")
    if missing_routes:
        failed = True
        print(f"Missing routes: {', '.join(missing_routes)}")
    if extra_routes:
        failed = True
        print(f"Extra routes: {', '.join(extra_routes)}")
    if missing_services:
        failed = True
        print(f"Missing API services: {', '.join(missing_services)}")
    if extra_services:
        failed = True
        print(f"Extra API services: {', '.join(extra_services)}")

    if failed:
        print("Decision: FAIL")
        return 1

    print("Decision: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

