from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


REPO_MARKER = Path("specs/AI_RULES.md")
GLOBAL_CORE_DOCS = [
    Path("specs/AI_RULES.md"),
    Path("specs/STEERING.md"),
    Path("specs/ARCHITECTURE.md"),
    Path("specs/PROTOTYPE_GLOBAL.md"),
    Path("specs/DATA_CONTRACT_GLOBAL.md"),
]

STAGE_ALIASES = {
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
    "spec": "spec",
    "/spec": "spec",
    "prototype": "prototype",
    "/prototype": "prototype",
    "prototype-code": "prototype-code",
    "/prototype-code": "prototype-code",
    "prototypecode": "prototype-code",
    "contract": "contract",
    "/contract": "contract",
    "design": "design",
    "/design": "design",
    "plan": "plan",
    "/plan": "plan",
    "fe-implement": "fe-implement",
    "feimplement": "fe-implement",
    "be-implement": "be-implement",
    "beimplement": "be-implement",
    "test": "test",
    "/test": "test",
    "retro": "retro",
    "retrospective": "retro",
}

STAGE_SPECS = {
    "analyze": {
        "scope": "global",
        "roles": ["Architect"],
        "required": [Path("specs/BUSINESS_REQUIREMENTS.md"), Path("AGENTS.md")],
    },
    "decompose": {
        "scope": "global",
        "roles": ["Architect"],
        "required": [Path("specs/SYSTEM_ANALYSIS.md"), Path("specs/BUSINESS_REQUIREMENTS.md")],
    },
    "prototype-global": {
        "scope": "global",
        "roles": ["Architect"],
        "required": [Path("specs/BUSINESS_REQUIREMENTS.md"), Path("specs/PROTOTYPE_REVIEW.md")],
    },
    "prototype-code-global": {
        "scope": "global",
        "roles": ["FE-GLOBAL", "Architect"],
        "required": [
            Path("specs/PROTOTYPE_GLOBAL.md"),
            Path("specs/skills/ui/design-system.md"),
            Path("specs/skills/ui/prototype-pro.md"),
        ],
    },
    "data-contract-global": {
        "scope": "global",
        "roles": ["Architect"],
        "required": [Path("specs/PROTOTYPE_GLOBAL.md"), Path("specs/ARCHITECTURE.md")],
    },
    "spec": {
        "scope": "module",
        "roles": ["Architect"],
        "required": [],
    },
    "prototype": {
        "scope": "module",
        "roles": ["FE-MODULE", "Architect"],
        "required": [
            "specs/modules/{module}/REQUIREMENTS.md",
            Path("specs/skills/ui/prototype-pro.md"),
            Path("specs/skills/ui/component-spec.md"),
        ],
    },
    "prototype-code": {
        "scope": "module",
        "roles": ["FE-MODULE", "Architect"],
        "required": ["specs/modules/{module}/PROTOTYPE.md"],
    },
    "contract": {
        "scope": "module",
        "roles": ["Architect"],
        "required": [
            "specs/modules/{module}/REQUIREMENTS.md",
            "specs/modules/{module}/PROTOTYPE.md",
            Path("specs/PROTOTYPE_REVIEW.md"),
        ],
    },
    "design": {
        "scope": "module",
        "roles": ["Architect"],
        "required": ["specs/modules/{module}/CONTRACT.md"],
    },
    "plan": {
        "scope": "module",
        "roles": ["Architect"],
        "required": [
            "specs/modules/{module}/DESIGN.md",
            "specs/modules/{module}/REQUIREMENTS.md",
        ],
    },
    "fe-implement": {
        "scope": "module",
        "roles": ["FE-MODULE"],
        "required": [
            "specs/modules/{module}/PROTOTYPE.md",
            "specs/modules/{module}/CONTRACT.md",
            "specs/modules/{module}/DESIGN.md",
            "specs/modules/{module}/TASKS.md",
        ],
    },
    "be-implement": {
        "scope": "module",
        "roles": ["BE-MODULE"],
        "required": [
            "specs/modules/{module}/REQUIREMENTS.md",
            "specs/modules/{module}/CONTRACT.md",
            "specs/modules/{module}/DESIGN.md",
            "specs/modules/{module}/TASKS.md",
        ],
    },
    "test": {
        "scope": "module",
        "roles": ["QA-MODULE", "Reviewer", "Architect"],
        "required": [
            "specs/modules/{module}/REQUIREMENTS.md",
            "specs/modules/{module}/CONTRACT.md",
            "specs/modules/{module}/DESIGN.md",
            "specs/modules/{module}/TASKS.md",
        ],
    },
    "retro": {
        "scope": "module",
        "roles": ["Architect", "Reviewer"],
        "required": [
            "specs/modules/{module}/STATUS_AND_GATE_CHECKLIST.md",
            "specs/modules/{module}/TEST_RESULT_SUMMARY.md",
            "specs/modules/{module}/PRETEST_CHECKLIST.md",
        ],
    },
}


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
    return STAGE_ALIASES.get(key, key)


def role_matches(role: str, allowed: list[str], module: str | None) -> bool:
    normalized = role.strip()
    for pattern in allowed:
        if pattern == "Architect" and normalized == "Architect":
            return True
        if pattern == "Reviewer" and normalized == "Reviewer":
            return True
        if pattern == "FE-GLOBAL" and normalized == "FE-global":
            return True
        if pattern == "FE-MODULE" and module and normalized == f"FE-{module}":
            return True
        if pattern == "BE-MODULE" and module and normalized == f"BE-{module}":
            return True
        if pattern == "QA-MODULE" and module and normalized == f"QA-{module}":
            return True
    return False


def stage_required_docs(stage: str, module: str | None) -> list[Path]:
    spec = STAGE_SPECS[stage]
    docs = list(GLOBAL_CORE_DOCS)
    for item in spec["required"]:
        if isinstance(item, Path):
            docs.append(item)
        else:
            if not module:
                raise ValueError(f"Stage {stage} requires a module id")
            docs.append(Path(item.format(module=module)))
    return docs


def rel(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def file_contains(path: Path, needle: str) -> bool:
    if not path.exists():
        return False
    content = path.read_text(encoding="utf-8")
    return needle in content


def global_prototype_frozen(root: Path) -> bool:
    return file_contains(root / "specs/PROTOTYPE_GLOBAL.md", "全局系统原型骨架-已冻结")


def module_prototype_frozen(root: Path, module: str) -> bool:
    return file_contains(
        root / f"specs/modules/{module}/PROTOTYPE.md",
        "模块系统原型骨架-已冻结",
    )


def contract_locked(root: Path, module: str) -> bool:
    return file_contains(
        root / f"specs/modules/{module}/CONTRACT.md",
        "模块 CONTRACT-已锁定",
    )


def prototype_review_frozen(root: Path, module: str) -> bool:
    path = root / "specs/PROTOTYPE_REVIEW.md"
    if not path.exists():
        return False
    pattern = re.compile(rf"\|\s*`?{re.escape(module)}`?\s*\|.*\|\s*已冻结\s*\|")
    for line in path.read_text(encoding="utf-8").splitlines():
        if pattern.search(line):
            return True
    return False

