from __future__ import annotations

import argparse
from pathlib import Path

from _common import DEFAULT_ROLE_BY_STAGE, find_repo_root, normalize_stage


PROMPTS = {
    "analyze": {
        "reads": [
            "specs/AI_RULES.md",
            "specs/STEERING.md",
            "specs/BUSINESS_REQUIREMENTS.md",
            "AGENTS.md",
        ],
        "task": "执行 /analyze，产出 specs/SYSTEM_ANALYSIS.md。",
        "requirements": [
            "识别项目当前主定位、宿主框架、技术路线和实施目标",
            "明确当前优先做什么，不优先做什么",
            "给出复用、改造、新建三类判断思路与主要风险",
        ],
    },
    "decompose": {
        "reads": [
            "specs/AI_RULES.md",
            "specs/STEERING.md",
            "specs/SYSTEM_ANALYSIS.md",
            "specs/BUSINESS_REQUIREMENTS.md",
        ],
        "task": "执行 /decompose，产出 specs/ARCHITECTURE.md。",
        "requirements": [
            "明确模块编号、名称、职责边界、依赖关系和实施顺序",
            "明确哪些能力复用 JeePlus，哪些需要新建",
            "不允许让宿主默认页面模型反向决定 TeamWorkFlow 模块边界",
        ],
    },
    "prototype-global": {
        "reads": [
            "specs/AI_RULES.md",
            "specs/STEERING.md",
            "specs/ARCHITECTURE.md",
            "specs/BUSINESS_REQUIREMENTS.md",
            "specs/PROTOTYPE_REVIEW.md",
        ],
        "task": "执行 /prototype global，产出 specs/PROTOTYPE_GLOBAL.md。",
        "requirements": [
            "定义全局页面地图、导航结构、壳层模型和布局原语",
            "定义各模块授权视图边界与共享组件清单",
            "不展开字段级接口细节",
        ],
    },
    "prototype-code-global": {
        "reads": [
            "specs/AI_RULES.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/skills/ui/design-system.md",
            "specs/skills/ui/component-spec.md",
            "specs/skills/ui/prototype-pro.md",
            "specs/skills/ui/shadcn.md",
        ],
        "task": "执行 /prototype-code global，产出 prototypes/shared/。",
        "requirements": [
            "生成全局 layout、shared components、globals.css、mock users、shared types",
            "保证 prototypes/ 与 src/ 物理隔离",
            "只做原型共享层，不写正式业务实现",
        ],
    },
    "data-contract-global": {
        "reads": [
            "specs/AI_RULES.md",
            "specs/STEERING.md",
            "specs/ARCHITECTURE.md",
            "specs/PROTOTYPE_GLOBAL.md",
            "specs/skills/api-standard.md",
            "specs/skills/design/database-design.md",
        ],
        "task": "执行 /data-contract global，产出 specs/DATA_CONTRACT_GLOBAL.md。",
        "requirements": [
            "锁定跨模块实体归属、外键白名单、跨模块 API 白名单",
            "产出全局 ERD、编码集和核心 Schema 骨架",
            "明确 sys_* 与 tw_* 的命名和复用边界",
        ],
    },
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render a standard TeamWorkFlow global-stage prompt.",
    )
    parser.add_argument("--stage", required=True, help="Global stage name")
    parser.add_argument("--role", help="Optional role override")
    parser.add_argument("--root", help="Repo root override")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    stage = normalize_stage(args.stage)
    if stage not in PROMPTS:
        raise SystemExit(f"Unsupported stage: {args.stage}")

    _ = Path(args.root).resolve() if args.root else find_repo_root(Path(__file__))
    role = args.role or DEFAULT_ROLE_BY_STAGE[stage]
    config = PROMPTS[stage]
    reads = "\n".join(f"- {item}" for item in config["reads"])
    requirements = "\n".join(f"- {item}" for item in config["requirements"])
    stage_label = {
        "analyze": "系统分析",
        "decompose": "系统拆解",
        "prototype-global": "全局原型",
        "prototype-code-global": "全局原型共享层",
        "data-contract-global": "全局数据契约",
    }[stage]
    prompt = (
        f"角色：{role}\n"
        f"模块：{stage_label}\n\n"
        f"请先读取：\n{reads}\n\n"
        f"任务：\n{config['task']}\n\n"
        f"要求：\n{requirements}\n"
    )
    print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

