# muse-agent-skills

Custom skills for the Muse / Hermes agent, kept as plain `SKILL.md` playbooks. Each skill is operational: SOP, checklists, error handling, and success criteria — not theory.

## Skills

### aws-amplify-deployment-engineer
Deploy, redeploy, rollback, and verify web apps on AWS Amplify Hosting: setup, GitHub integration, build configuration, environment variables, custom domains and DNS, and troubleshooting. A deployment only counts as done after the live URL is fetched and the expected content is seen.

### competition-eligibility-preflight
Verify a competition or hackathon from its official source before committing time or money: Indonesia eligibility, KYC, fees and payment gates, account requirements, deadlines in WIB, submission format, and AI-use rules. Ends in a GO / NO-GO / GO WITH CONDITIONS decision with reasons.

### project-delivery-orchestrator
Coordinates a project end to end: intake, skill routing via discovery, task/dependency management with PROJECT-STATUS.md, approval gates, verification with evidence, and failure recovery. Never marks a project COMPLETED before acceptance criteria are verified.

## Install

See [INSTALL.md](INSTALL.md).

## Rules these skills enforce

- Official documentation and organizer rules are the source of truth; aggregators are leads only.
- No payments, paid resources, KYC, or account changes without explicit user approval.
- No credentials, API keys, or passwords in this repo, ever.
- No claiming "live" or "eligible" before verification.

## License

MIT — see [LICENSE](LICENSE).
