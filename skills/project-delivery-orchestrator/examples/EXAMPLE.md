# Example: ship a small web app to a competition

Goal: enter a web-app competition with a live app.
Classification: competition + development + deployment.

Tasks:
1. Preflight eligibility — skill: competition-eligibility-preflight — depends on: none
2. Build app — general development — depends on: 1 (GO decision)
3. Deploy and verify live URL — skill: aws-amplify-deployment-engineer — depends on: 2, user approval for any paid resource
4. Submit — depends on: 3 verified, user approval to submit

PROJECT-STATUS.md shape:

```markdown
# Project: <name>
Goal: ...
Deliverables: live URL, repo, submission confirmation
Acceptance criteria: eligibility GO verified; live URL returns expected content; submission accepted

| id | task | skill | depends | status |
|----|------|-------|---------|--------|
| 1 | Preflight | competition-eligibility-preflight | - | COMPLETED |
| 2 | Build | - | 1 | RUNNING |
| 3 | Deploy | aws-amplify-deployment-engineer | 2 | PENDING |
| 4 | Submit | - | 3 | PENDING |

Decisions: ...
Assumptions: ...
Blockers: ...
Evidence: preflight report URL/date; live URL check output; submission ID
```

If task 1 returns NO-GO, tasks 2-4 never start and the project closes as blocked with the reason recorded — that is the orchestrator working correctly, not failing.
