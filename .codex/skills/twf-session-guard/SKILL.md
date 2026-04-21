---
name: twf-session-guard
description: Guard TeamWorkFlow sessions by enforcing explicit role and module declaration, required global document reads, stage entry gates, and allowed output boundaries. Use when Codex starts any TeamWorkFlow task, when a user asks for /analyze /decompose /prototype /contract /design /implement /test, or when a session may have drifted across roles, modules, or stages.
---

# TeamWorkFlow Session Guard

Use this skill before any TeamWorkFlow stage work.

## Start Every Session This Way

1. Declare exactly one role.
2. Declare exactly one module or one global stage.
3. State the exact target stage.

Use a header like this:

```text
角色：Architect / FE-mod-001 / BE-mod-001 / QA-mod-001 / Reviewer
模块：全局步骤 或 mod-00x 模块名
目标阶段：/spec /prototype /contract /design /implement /test
```

## Load Required Global Context

Always read:

- `specs/AI_RULES.md`
- `specs/STEERING.md`
- `specs/ARCHITECTURE.md`
- `specs/PROTOTYPE_GLOBAL.md`
- `specs/DATA_CONTRACT_GLOBAL.md`

If the task is module-specific, also read the minimum stage-specific module files before writing anything.

## Reject Invalid Session Shapes

Stop and realign if any of the following is true:

- more than one role is active in the same session
- more than one module is being implemented in the same session
- the request tries to combine multiple workflow stages in one output
- the request asks to bypass `specs/` and define business rules directly from chat

## Enforce Stage Gates

Apply these hard gates:

- do not enter `/contract` before the module prototype is frozen
- do not enter `/design` before `CONTRACT.md` is locked
- do not enter `/plan` before `DESIGN.md` is stable
- do not enter `/implement` before `TASKS.md` exists
- do not treat first-round development as final closure

If a gate is not met, say exactly which prerequisite is missing and stop stage execution.

## Route to the Correct Skill

After validation, hand off to the next skill:

- global stages: `twf-global-architect`
- module spec stages: `twf-module-spec`
- frontend implementation: `twf-fe-implement`
- backend implementation: `twf-be-implement`
- test and review stages: `twf-qa-review`

## Keep Outputs Narrow

Produce only the artifact for the current stage.

Examples:

- `/spec mod-001` -> `REQUIREMENTS.md`
- `/prototype mod-001` -> `PROTOTYPE.md`
- `FE /implement mod-001` -> frontend production code only
- `/test mod-001` -> test documents and recorded results

Do not silently expand into the next stage.

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/check_session_gate.py`
- `scripts/check_required_docs.py`
- `references/read-matrix.md`
- `references/gate-rules.md`
