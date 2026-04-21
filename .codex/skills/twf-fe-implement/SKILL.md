---
name: twf-fe-implement
description: Implement TeamWorkFlow frontend production code for one frozen module at a time. Use when Codex must turn a locked prototype, contract, design, and task set into real frontend pages, routes, components, and API calls without importing prototype code.
---

# TeamWorkFlow FE Implement

Use this skill only after the module scope is frozen.

## Start With Guard Checks

Before coding:

1. run the `twf-session-guard` logic
2. confirm the role is `FE-mod-00x`
3. confirm `PROTOTYPE.md`, `CONTRACT.md`, `DESIGN.md`, and `TASKS.md` all exist

If any of those inputs are missing, do not start implementation.

## Read the Correct Inputs

Always read:

- `specs/AI_RULES.md`
- `specs/PROTOTYPE_GLOBAL.md`
- `specs/modules/<mod-00x>/PROTOTYPE.md`
- `specs/modules/<mod-00x>/CONTRACT.md`
- `specs/modules/<mod-00x>/DESIGN.md`
- `specs/modules/<mod-00x>/TASKS.md`

Then load supporting references as needed:

- `specs/skills/ui/design-system.md`
- `specs/skills/ui/component-spec.md`
- `specs/skills/ui/shadcn.md`
- `specs/skills/coding/tdd.md`
- `specs/skills/coding/refactoring.md`

## Implement Only Frozen Scope

Only build:

- frozen pages
- approved routes
- approved components
- approved frontend state handling
- approved API integrations

Do not expand into extra pages or speculative features.

## Hard Frontend Rules

Never do any of the following:

- import from `prototypes/`
- treat mock data as production data
- redefine contract fields in the UI layer
- bypass loading, empty, or error states

## Execution Flow

1. map `PROTOTYPE.md` pages to production routes and components
2. map `CONTRACT.md` layer 3 requirements to props, page state, and service calls
3. implement task by task
4. keep the visual intent from the frozen prototype
5. run the smallest meaningful validation after each logical slice

## Validation Expectations

Prefer these checks when available:

- frontend build
- route registration check
- page smoke validation
- API call path sanity check

Record anything important for QA handoff.

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/check_no_prototype_import.py`
- `scripts/check_fe_scope.py`
- `scripts/collect_fe_validation.py`
- `references/fe-read-matrix.md`
- `references/implementation-rules.md`
