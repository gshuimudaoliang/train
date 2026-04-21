from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")


@dataclass
class Endpoint:
    method: str
    path: str
    source_file: str
    line_no: int
    protected: bool
    security_annotations: list[str] = field(default_factory=list)


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / REPO_MARKER).exists():
            return candidate
    raise FileNotFoundError(f"Could not locate repo root from {start}")


def backend_module_dir(root: Path, module: str) -> Path:
    return root / "jp-console" / "jeeplus-module" / "teamworkflow" / f"teamworkflow-{module}-auth"


def backend_java_root(root: Path, module: str) -> Path:
    return backend_module_dir(root, module) / "src" / "main" / "java"


def controller_files(root: Path, module: str) -> list[Path]:
    java_root = backend_java_root(root, module)
    if not java_root.exists():
        return []
    return sorted(java_root.rglob("*Controller.java"))


def sql_init_file(root: Path, module: str) -> Path:
    return root / "docs" / "sql" / module / f"{module}-init.sql"


def contract_file(root: Path, module: str) -> Path:
    return root / "specs" / "modules" / module / "CONTRACT.md"


def _extract_first_quoted_value(line: str) -> str:
    match = re.search(r'"([^"]*)"', line)
    return match.group(1) if match else ""


def _join_paths(base: str, sub: str) -> str:
    if not base:
        return sub or "/"
    if not sub:
        return base
    if sub.startswith("/"):
        return base.rstrip("/") + sub
    return base.rstrip("/") + "/" + sub.lstrip("/")


def extract_contract_endpoints(path: Path) -> list[tuple[str, str]]:
    if not path.exists():
        return []
    in_section = False
    endpoints: list[tuple[str, str]] = []
    pattern = re.compile(r"^####\s+\d+\.\s+`(GET|POST|PUT|DELETE)\s+([^`]+)`")
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("## 5. Layer 2"):
            in_section = True
            continue
        if in_section and stripped.startswith("## 6. Layer 3"):
            break
        if not in_section:
            continue
        match = pattern.match(stripped)
        if match:
            endpoints.append((match.group(1), match.group(2)))
    return endpoints


def parse_controller_endpoints(path: Path, repo_root: Path) -> list[Endpoint]:
    lines = path.read_text(encoding="utf-8").splitlines()
    class_base = ""
    class_found = False
    for line in lines:
        stripped = line.strip()
        if re.search(r"\bclass\b", stripped):
            class_found = True
            break
        if stripped.startswith("@RequestMapping"):
            class_base = _extract_first_quoted_value(stripped)
    if not class_found:
        return []

    endpoints: list[Endpoint] = []
    pending_security: list[str] = []
    pending_mapping: tuple[str, str, int] | None = None

    mapping_pattern = re.compile(r"@(GetMapping|PostMapping|PutMapping|DeleteMapping)(?:\((.*)\))?")
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not class_found:
            continue
        if stripped.startswith("@PreAuthorize") or stripped.startswith("@RequiresPermissions") or stripped.startswith("@RequiresAuthentication"):
            pending_security.append(stripped)
            continue
        mapping_match = mapping_pattern.search(stripped)
        if mapping_match:
            verb = mapping_match.group(1).replace("Mapping", "").upper()
            args = mapping_match.group(2) or ""
            method_path = _extract_first_quoted_value(args) if args else ""
            pending_mapping = (verb, _join_paths(class_base, method_path), idx)
            continue
        if pending_mapping and stripped.startswith("public "):
            verb, full_path, line_no = pending_mapping
            endpoints.append(
                Endpoint(
                    method=verb,
                    path=full_path,
                    source_file=path.relative_to(repo_root).as_posix(),
                    line_no=line_no,
                    protected=bool(pending_security),
                    security_annotations=list(pending_security),
                )
            )
            pending_mapping = None
            pending_security = []
            continue
        if not stripped and pending_mapping is None:
            pending_security = []
    return endpoints


def collect_actual_endpoints(root: Path, module: str) -> list[Endpoint]:
    collected: list[Endpoint] = []
    for file in controller_files(root, module):
        collected.extend(parse_controller_endpoints(file, root))
    return collected

