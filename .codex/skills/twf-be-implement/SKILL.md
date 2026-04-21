---
name: twf-be-implement
description: Implement TeamWorkFlow backend production code for one locked module at a time. Use when Codex must turn a frozen module contract, design, and task list into real services, controllers, repositories, SQL, and configuration while preserving host-framework reuse, security, and contract integrity.
---

# TeamWorkFlow BE Implement

Use this skill only after module contract and design are stable.

## Start With Guard Checks

Before coding:

1. run the `twf-session-guard` logic
2. confirm the role is `BE-mod-00x`
3. confirm `CONTRACT.md`, `DESIGN.md`, and `TASKS.md` are available

Do not start backend implementation from prototype or chat intent alone.

## Read the Correct Inputs

Always read:

- `specs/AI_RULES.md`
- `specs/DATA_CONTRACT_GLOBAL.md`
- `specs/modules/<mod-00x>/REQUIREMENTS.md`
- `specs/modules/<mod-00x>/CONTRACT.md`
- `specs/modules/<mod-00x>/DESIGN.md`
- `specs/modules/<mod-00x>/TASKS.md`

Then load supporting references as needed:

- `specs/skills/api-standard.md`
- `specs/skills/error-handling.md`
- `specs/skills/design/architecture-patterns.md`
- `specs/skills/design/database-design.md`
- `specs/skills/coding/secure-coding.md`
- `specs/skills/coding/tdd.md`

## Implement Only Locked Contract Scope

Only build:

- approved database changes
- approved services and repositories
- approved APIs
- approved security checks
- approved SQL and configuration landing points

Do not create extra cross-module APIs or entities outside the locked contract.

## Hard Backend Rules

Always preserve these constraints:

- reuse host `sys_*` master data where required
- respect `tw_*` naming conventions
- apply authentication and permission checks on every endpoint
- keep API shapes aligned with the locked contract
- update SQL or config artifacts when the design requires them

## Execution Flow

1. map design layers to real code locations
2. implement task by task
3. validate security expectations for each endpoint
4. add or update SQL artifacts where needed
5. run the smallest meaningful backend validation after each slice

## Validation Expectations

Prefer these checks when available:

- module compile or targeted build
- backend test run or smoke validation
- SQL landing verification
- permission-path sanity check

Record implementation notes that QA and Reviewer will need.

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/check_api_contract_scope.py`
- `scripts/check_auth_and_permission.py`
- `scripts/collect_be_validation.py`
- `references/be-read-matrix.md`
- `references/host-reuse-rules.md`
