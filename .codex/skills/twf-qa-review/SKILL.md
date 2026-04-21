---
name: twf-qa-review
description: Run TeamWorkFlow quality and closure stages for one module at a time, including /test, acceptance preparation, PR Review and CI readiness checks, and delivery retrospective updates. Use when Codex must verify frozen scope, record execution results, summarize remaining gates, or prepare a module for final review.
---

# TeamWorkFlow QA Review

Use this skill for one module and one closure stage at a time.

## Start With Guard Checks

Before working:

1. run the `twf-session-guard` logic
2. confirm the module is explicit
3. confirm the target activity is one of the supported closure stages

## Supported Activities

Use this mapping:

| Activity | Primary outputs |
| --- | --- |
| `/test` | `TEST_CASES.md`, `TEST_RESULT_SUMMARY.md`, `PRETEST_CHECKLIST.md` |
| acceptance preparation | acceptance notes and current status summary |
| PR Review / CI readiness | review checklist and missing-gate list |
| delivery retrospective | `STATUS_AND_GATE_CHECKLIST.md`, `交付过程.md` |

## Read the Correct Inputs

Always read:

- `specs/AI_RULES.md`
- `specs/modules/<mod-00x>/REQUIREMENTS.md`
- `specs/modules/<mod-00x>/CONTRACT.md`
- `specs/modules/<mod-00x>/DESIGN.md`
- `specs/modules/<mod-00x>/TASKS.md`

Then add only what the stage needs:

- for `/test`: current implementation directories and existing test documents
- for review readiness: recorded FE / BE validation results
- for retro: status checklists, test summaries, and final implementation paths

## Core QA Rules

Always keep these boundaries:

- test only the frozen scope
- separate executed facts from assumptions
- distinguish first-round completion from final closure
- do not silently mark review or CI as passed when they were skipped

## What to Produce

### `/test`

- write or update `TEST_CASES.md`
- record actual execution in `TEST_RESULT_SUMMARY.md`
- summarize readiness and remaining gates in `PRETEST_CHECKLIST.md`

### Acceptance Preparation

- summarize what is ready for PM and owner review
- list remaining visual, permission, or integration risks

### PR Review / CI Readiness

- verify whether review inputs are present
- note what is still missing before final merge confidence

### Delivery Retrospective

- update module state clearly
- summarize what ran well, what was skipped, and what still blocks closure

## Use Existing Reference Skills Instead of Rewriting Them

Prefer these repo references:

- `specs/skills/test-patterns.md`
- `specs/skills/code-review.md`
- `specs/skills/coding/tdd.md`
- `specs/skills/coding/refactoring.md`

## Bundled Resources

Use these bundled resources when working with the skill:

- `scripts/qa_readiness_check.py`
- `scripts/collect_validation_results.py`
- `scripts/review_gate_check.py`
- `scripts/update_delivery_status.py`
- `references/qa-stage-map.md`
- `references/retro-rules.md`
- `assets/templates/TEST_CASES.md`
- `assets/templates/TEST_RESULT_SUMMARY.md`
- `assets/templates/PRETEST_CHECKLIST.md`
- `assets/templates/STATUS_AND_GATE_CHECKLIST.md`
- `assets/templates/交付过程.md`
