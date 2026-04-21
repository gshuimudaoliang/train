from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")
GLOBAL_STAGE_ALIASES = {
    "analyze": "analyze",
    "/analyze": "analyze",
    "decompose": "decompose",
    "/decompose": "decompose",
    "prototype-global": "prototype-global",
    "/prototype-global": "prototype-global",
    "prototypeglobal": "prototype-global",
    "global-prototype": "prototype-global",
    "prototype-code-global": "prototype-code-global",
    "/prototype-code-global": "prototype-code-global",
    "prototypecodeglobal": "prototype-code-global",
    "global-prototype-code": "prototype-code-global",
    "data-contract-global": "data-contract-global",
    "/data-contract-global": "data-contract-global",
    "datacontractglobal": "data-contract-global",
    "global-data-contract": "data-contract-global",
}

DOC_OUTPUTS = {
    "analyze": Path("specs/SYSTEM_ANALYSIS.md"),
    "decompose": Path("specs/ARCHITECTURE.md"),
    "prototype-global": Path("specs/PROTOTYPE_GLOBAL.md"),
    "data-contract-global": Path("specs/DATA_CONTRACT_GLOBAL.md"),
}

DEFAULT_ROLE_BY_STAGE = {
    "analyze": "Architect",
    "decompose": "Architect",
    "prototype-global": "Architect",
    "prototype-code-global": "FE-global",
    "data-contract-global": "Architect",
}

GLOBAL_MODULE_PATTERN = re.compile(r"`(mod-\d{3})`")


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / REPO_MARKER).exists():
            return candidate
    raise FileNotFoundError(f"Could not locate repo root from {start}")


def normalize_stage(stage: str) -> str:
    key = stage.strip().lower().replace(" ", "-").replace("_", "-")
    return GLOBAL_STAGE_ALIASES.get(key, key)


def template_root() -> Path:
    return Path(__file__).resolve().parents[1] / "assets" / "templates"


def template_for_stage(stage: str) -> Path:
    if stage not in DOC_OUTPUTS:
        raise ValueError(f"Stage {stage} does not scaffold a Markdown document")
    return template_root() / DOC_OUTPUTS[stage].name


def render_template(stage: str, role: str) -> str:
    content = template_for_stage(stage).read_text(encoding="utf-8")
    return (
        content.replace("<YYYY-MM-DD>", date.today().isoformat())
        .replace("<ROLE>", role)
    )


def extract_architecture_modules(path: Path) -> list[str]:
    if not path.exists():
        return []
    modules: list[str] = []
    in_table = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("| `mod-001`"):
            in_table = True
        if in_table:
            if not stripped.startswith("|"):
                break
            matches = GLOBAL_MODULE_PATTERN.findall(stripped)
            if matches:
                modules.append(matches[0])
    return sorted(set(modules))


def extract_prototype_modules(path: Path) -> list[str]:
    if not path.exists():
        return []
    modules = sorted(set(re.findall(r"/proto/(mod-\d{3})", path.read_text(encoding="utf-8"))))
    return modules


def extract_data_contract_modules(path: Path) -> list[str]:
    if not path.exists():
        return []
    modules: list[str] = []
    capture = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("### 4.1 模块编码"):
            capture = True
            continue
        if capture and stripped.startswith("### 4.2"):
            break
        if capture:
            match = re.search(r"`(mod-\d{3})`", stripped)
            if match:
                modules.append(match.group(1))
    return sorted(set(modules))


def extract_data_contract_stage_codes(path: Path) -> list[str]:
    if not path.exists():
        return []
    stages: list[str] = []
    capture = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("### 4.2 阶段编码"):
            capture = True
            continue
        if capture and stripped.startswith("### 4.3"):
            break
        if capture:
            match = re.match(r"^-\s+`([^`]+)`", stripped)
            if match:
                stages.append(match.group(1))
    return stages


def global_prototype_frozen(path: Path) -> bool:
    if not path.exists():
        return False
    return "全局系统原型骨架-已冻结" in path.read_text(encoding="utf-8")


def prototype_shared_core_files(root: Path) -> list[str]:
    required = [
        "prototypes/shared/globals.css",
        "prototypes/shared/layout/AppSidebar.tsx",
        "prototypes/shared/layout/AppHeader.tsx",
        "prototypes/shared/layout/PageContainer.tsx",
        "prototypes/shared/mock/users.ts",
    ]
    present: list[str] = []
    for item in required:
        if (root / item).exists():
            present.append(item)
    return present
