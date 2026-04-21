---
name: twf-global-architect
description: Run TeamWorkFlow global-stage work for /analyze, /decompose, /prototype global, /prototype-code global, and /data-contract global. Use when Codex must update global architecture, global prototype rules, shared prototype shell, or cross-module data-contract decisions that affect more than one module.
---

# TeamWorkFlow Global Architect

Use this skill for one global stage at a time.

## Start With Guard Checks

Before doing anything else:

1. run the `twf-session-guard` logic
2. confirm the role is appropriate for the target stage
3. identify the single target output file or directory

## Supported Stages

Use this mapping:

| Stage | Primary output |
| --- | --- |
| `/analyze` | `specs/SYSTEM_ANALYSIS.md` |
| `/decompose` | `specs/ARCHITECTURE.md` |
| `/prototype global` | `specs/PROTOTYPE_GLOBAL.md` |
| `/prototype-code global` | `prototypes/shared/` |
| `/data-contract global` | `specs/DATA_CONTRACT_GLOBAL.md` |

Do not combine two global stages in one pass.

## Read the Minimum Required Inputs

Always read the global core set first.

Then add only the stage-specific inputs:

- `/analyze`: `specs/BUSINESS_REQUIREMENTS.md`, `AGENTS.md`
- `/decompose`: `specs/SYSTEM_ANALYSIS.md`, `specs/BUSINESS_REQUIREMENTS.md`
- `/prototype global`: `specs/BUSINESS_REQUIREMENTS.md`, `specs/PROTOTYPE_REVIEW.md`
- `/prototype-code global`: `specs/skills/ui/design-system.md`, `specs/skills/ui/prototype-pro.md`
- `/data-contract global`: module contracts only when needed to anchor canonical names

## Produce Only Canonical Global Decisions

For each stage, focus on the correct level of abstraction:

- `/analyze`: define direction, risks, and implementation focus
- `/decompose`: define modules, boundaries, dependencies, and rollout order
- `/prototype global`: define shell, navigation, page map, layout primitives, and authorized module views
- `/prototype-code global`: build shared prototype shell only, never production code
- `/data-contract global`: lock cross-module entity ownership, foreign keys, APIs, and canonical naming

## Enforce Global Constraints

Never violate these rules:

- `specs/` remains the only source of truth
- do not let host framework defaults redefine module boundaries
- do not let `prototypes/` leak into `src/`
- do not invent cross-module entities or APIs outside `DATA_CONTRACT_GLOBAL.md`

## Escalate When You Hit Cross-Document Drift

If two global documents conflict:

1. identify the current source-of-truth order
2. resolve toward the higher-priority locked document
3. note any downstream documents that must be synchronized later

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/scaffold_global_doc.py`
- `scripts/check_global_sync.py`
- `scripts/render_global_prompt.py`
- `references/global-stage-map.md`
- `references/output-matrix.md`
- `assets/templates/SYSTEM_ANALYSIS.md`
- `assets/templates/ARCHITECTURE.md`
- `assets/templates/PROTOTYPE_GLOBAL.md`
- `assets/templates/DATA_CONTRACT_GLOBAL.md`
