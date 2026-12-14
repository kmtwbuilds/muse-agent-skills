# Operational Test Report — v2.0

Date: 2026-12-14. Local fixtures and simulations only. No AWS resources created, no payments, no account or deployment changes, no real credentials used.
Runner: `tests/operational_test.py` (decision logic mirroring the SKILL.md v2 rules), plus `tests/validate_skills.py` for structure/frontmatter.
Result: **21/21 passed**, validation passed. Re-run after every change: `python3 tests/operational_test.py && python3 tests/validate_skills.py`

## A. competition-eligibility-preflight

| # | Scenario | Expected | Actual | Result |
|---|----------|----------|--------|--------|
| 1 | Indonesia explicitly excluded | EXCLUDED / NO-GO | EXCLUDED / NO-GO | PASS |
| 2 | Indonesia unmentioned in banned or accepted lists | UNVERIFIED / NO-GO | UNVERIFIED / NO-GO | PASS |
| 3 | Indonesia eligible, payout to Indonesia unverified | UNVERIFIED / NO-GO | UNVERIFIED / NO-GO | PASS |
| 4 | All critical requirements verified | ELIGIBLE / GO | ELIGIBLE / GO | PASS |
| 5-13 | False-GO guard: each critical item removed one at a time (eligibility, residency, age, account, costs, payout, deadline, AI policy, submission) | UNVERIFIED / NO-GO every time | UNVERIFIED / NO-GO every time | PASS |

No false GO observed. Real-world corroboration: the AWS Amplify Your Ideas preflight on 2026-12-14 returned NO-GO because Indonesia is explicitly excluded in the official rules.

## B. aws-amplify-deployment-engineer

| # | Scenario | Expected | Actual | Result |
|---|----------|----------|--------|--------|
| 1 | Next.js monorepo, app in `apps/web` | Root directory detected as `apps/web` | `apps/web` | PASS |
| 2 | Secret in `NEXT_PUBLIC_API_KEY` | Exposure blocked and named | BLOCKED: NEXT_PUBLIC_API_KEY | PASS |
| 2b | Clean env (public name + server secret) | OK | OK | PASS |
| 3 | IAM policy with AdministratorAccess | Flagged, least privilege recommended | REDUCE: AdministratorAccess | PASS |
| 3b | Scoped IAM actions | Least-privilege OK | LEAST-PRIVILEGE OK | PASS |
| 4 | Rollback without approval | Hold | HOLD: approval required | PASS |
| 4b | Rollback approved, target unverified | Hold | HOLD: target unverified | PASS |
| 4c | Rollback approved and target verified | Rollback to known-good job, then verify content marker | ROLLBACK to job-42 then verify content marker | PASS |

No destructive deployment action is taken without approval in any scenario.

## C. Compatibility

Both skills remain single-folder `SKILL.md` with name/description/version frontmatter, installed under `~/workspace/custom-skills/`, and are discoverable via skill search. Validation test passed after revision.

## Known limitation

GitHub Actions workflow file exists locally (`.github/workflows/validate.yml`) but could not be pushed: the available token lacks the `workflow` scope. Automated validation therefore runs locally until the workflow is pushed with a properly scoped token. This failure is recorded, not hidden.
