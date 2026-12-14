---
name: project-delivery-orchestrator
description: Coordinate a project end to end — intake, skill routing via discovery, task and dependency management with PROJECT-STATUS.md, approval gates, verification with evidence, and failure recovery. Use when a goal needs multiple skills or steps and progress must survive interruption. Never mark a project COMPLETED before its acceptance criteria are verified.
version: 2.1.0
---

# Project Delivery Orchestrator

Turn a user goal into a structured workflow, route each part to the right specialist skill, track progress durably, and verify the final result with evidence. This skill coordinates; it does not replace specialist skills and must not duplicate their capabilities.

## 1. Project intake

Before any execution, record in the project workspace:

- **Goal**: what outcome the user wants, in their terms.
- **Deliverables**: concrete artifacts or results that will exist when done.
- **Deadline**: exact date/time and timezone, or "none stated".
- **Constraints**: budget, accounts, devices, no-go actions, approvals required.
- **Acceptance criteria**: checkable conditions that define success. If the user did not state them, propose them and confirm only if they change the work.

If information is missing, ask only what genuinely blocks the work. Everything else: choose a sensible default, record it as an assumption, and proceed.

Classify the project: research, development, security, deployment, content, competition, or a combination. Classification decides which specialist skills are candidates.

## 2. Skill routing

- Discover skills dynamically (skill search/discovery) for each work type. Never assume a skill exists until discovery returns it.
- Read the chosen skill's `SKILL.md` before running it. Follow its SOP, gates, and success criteria; do not override them.
- Prefer the most specific specialist skill. If two skills overlap, pick one owner per task and record why.
- If no skill is found for a task: say so plainly, then either do the task directly with general tools (recorded as no-skill work), propose building a new skill, or mark the task BLOCKED. Never pretend a missing skill ran.
- Do not re-implement capability a specialist skill already owns.

## 3. Workflow management

- Break the project into tasks with explicit dependencies. A task may start only when its dependencies are COMPLETED (or explicitly waived by the user).
- Every task carries one status: `PENDING`, `RUNNING`, `BLOCKED`, `FAILED`, or `COMPLETED`.
- Maintain `PROJECT-STATUS.md` in the project workspace with: goal, deliverables, acceptance criteria, task table (id, task, skill, dependencies, status), decisions, assumptions, blockers, and verification evidence.
- Update `PROJECT-STATUS.md` at every status change, decision, and verification — not only at the end.
- If work is interrupted, resume from `PROJECT-STATUS.md`: re-check RUNNING tasks' actual state before continuing; never restart completed work blindly.

## 4. Safety and approval

- Explicit user approval is required before: payments, production deployments, account changes, data deletion, submissions, or any risky external action. Approval covers only the exact action approved.
- Permission to plan is not permission to execute. A researched option is not an approved option.
- Stop the workflow when eligibility, safety, or a critical prerequisite is unmet (for competitions, the competition-eligibility-preflight decision governs; for deployments, the deployment skill's gates govern).
- Never bypass a specialist skill's failure by inventing its result. A failed skill means a FAILED or BLOCKED task with the error recorded.

## 5. Verification

Distinguish three states and never blur them:

- **Attempted**: work was started.
- **Ran**: the tool/skill finished without error.
- **Verified**: the deliverable was checked against acceptance criteria with evidence (live URL fetched, file exists and was read back, test output, official page quote).

Rules:
- Every deliverable needs evidence recorded in `PROJECT-STATUS.md`.
- A project is `COMPLETED` only when every acceptance criterion is verified. Otherwise it is in progress, blocked, or failed — say which.
- Final report: results, evidence, failures, and remaining work. No silent omissions.

## 6. Failure recovery

- On skill/task failure: record the exact error, context, and what was already changed externally.
- Try safe recovery when available (retry a read, fix input, switch to a documented fallback). One change at a time.
- Before repeating any external action that might already have succeeded (deploy, submit, send, pay), check its actual status first. Never duplicate it blindly.
- Report failures honestly and promptly, with the smallest next step. Hiding a failure is a worse failure.

## 7. Testing this skill

Local fixtures and simulations live in the repo tests (`tests/orchestrator_test.py`) covering: single-skill project, multi-skill with dependencies, missing skill, specialist failure, interrupted workflow resume, approval-required task, unmet acceptance criteria, and a fully evidenced success. Run them after every change, together with the repo's other tests.

Do not claim this orchestrator can run every skill until discovery and simulation have actually exercised the routing. Claims match tested scope.

## Example

See `examples/EXAMPLE.md` for a worked multi-skill project with its `PROJECT-STATUS.md` shape.
