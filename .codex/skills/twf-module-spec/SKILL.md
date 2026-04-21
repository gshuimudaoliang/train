---
name: twf-module-spec
description: Run TeamWorkFlow module specification stages for one module at a time, including /spec, /prototype, /prototype-code, /contract, /design, and /plan. Use when Codex must freeze module scope, produce module prototype artifacts, lock the module contract, define implementation design, or break work into executable tasks.
---

# TeamWorkFlow Module Spec

Use this skill for one module and one stage at a time.

## Start With Guard Checks

Before working:

1. run the `twf-session-guard` logic
2. confirm the module id is explicit, such as `mod-001`
3. confirm the target stage is exactly one of the supported stages

## Supported Stages

Use this mapping:

| Stage | Output |
| --- | --- |
| `/spec` | `specs/modules/<mod-00x>/REQUIREMENTS.md` |
| `/prototype` | `specs/modules/<mod-00x>/PROTOTYPE.md` |
| `/prototype-code` | `prototypes/<mod-00x>/` |
| `/contract` | `specs/modules/<mod-00x>/CONTRACT.md` |
| `/design` | `specs/modules/<mod-00x>/DESIGN.md` |
| `/plan` | `specs/modules/<mod-00x>/TASKS.md` |

Do not emit artifacts for adjacent stages unless the user explicitly changes stages.

## Load Stage-Specific Context

Use the minimum read set:

- `/spec`: module-independent global docs only
- `/prototype`: `REQUIREMENTS.md`, `specs/skills/ui/prototype-pro.md`, `specs/skills/ui/component-spec.md`
- `/prototype-code`: frozen `PROTOTYPE.md`
- `/contract`: `REQUIREMENTS.md`, `PROTOTYPE.md`, `specs/PROTOTYPE_REVIEW.md`, `DATA_CONTRACT_GLOBAL.md`
- `/design`: `CONTRACT.md`, `FRAMEWORK_ADAPTATION.md`, architecture-pattern references
- `/plan`: `CONTRACT.md`, `DESIGN.md`

## Enforce Stage Gates

Refuse to continue if:

- `/prototype` tries to ignore `PROTOTYPE_GLOBAL.md`
- `/contract` starts before prototype freeze
- `/design` starts before `CONTRACT.md` is locked
- `/plan` starts before implementation design is stable

## Follow Stage-Specific Rules

### `/spec`

- define module objective, scope, success criteria, host reuse strategy, and frozen scope
- keep it module-local

### `/prototype`

- follow Step A -> Step B -> Step C
- cite `PROTOTYPE_GLOBAL.md` when defining shell and layout boundaries
- cover `loading / empty / error / permission_denied`

### `/prototype-code`

- implement only frozen prototype pages
- use mock data
- never connect production code or import `src/`

### `/contract`

- lock Layer 1, Layer 2, and Layer 3 boundaries only for the frozen module scope
- stay consistent with `DATA_CONTRACT_GLOBAL.md`

### `/design`

- define implementation layering and real code landing zones
- do not back-edit the contract

### `/plan`

- split work into executable tasks with clear dependency order
- keep task granularity actionable for FE and BE

## Use Existing Reference Skills Instead of Rewriting Them

Prefer these repo references:

- `specs/skills/ui/design-system.md`
- `specs/skills/ui/component-spec.md`
- `specs/skills/ui/prototype-pro.md`
- `specs/skills/design/architecture-patterns.md`
- `specs/skills/design/database-design.md`

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/scaffold_module_doc.py`
- `scripts/check_module_stage_gate.py`
- `scripts/freeze_guard.py`
- `scripts/render_module_prompt.py`
- `references/module-stage-map.md`
- `references/prototype-step-rules.md`
- `references/contract-lock-rules.md`
- `assets/templates/REQUIREMENTS.md`
- `assets/templates/PROTOTYPE.md`
- `assets/templates/CONTRACT.md`
- `assets/templates/DESIGN.md`
- `assets/templates/TASKS.md`
