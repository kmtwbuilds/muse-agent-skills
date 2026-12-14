# Install

These skills follow the custom-skill format already used by this agent: one folder per skill containing a `SKILL.md` with `name` and `description` frontmatter, installed under `~/workspace/custom-skills/`.

## Option A — clone and copy

```bash
git clone https://github.com/Babi-1987/muse-agent-skills.git
cp -r muse-agent-skills/skills/aws-amplify-deployment-engineer ~/workspace/custom-skills/
cp -r muse-agent-skills/skills/competition-eligibility-preflight ~/workspace/custom-skills/
```

## Option B — copy from a local checkout

```bash
cp -r skills/aws-amplify-deployment-engineer ~/workspace/custom-skills/
cp -r skills/competition-eligibility-preflight ~/workspace/custom-skills/
```

## Verify the install

Each skill must exist at:

- `~/workspace/custom-skills/aws-amplify-deployment-engineer/SKILL.md`
- `~/workspace/custom-skills/competition-eligibility-preflight/SKILL.md`

Then confirm the agent can find them with a skill search for "aws amplify deployment" and "competition eligibility preflight", and read each `SKILL.md` back. If search does not surface a skill, check the folder name matches the `name` field in its frontmatter exactly.

## Update

Pull the repo and copy the skill folders again, overwriting the installed copies. Local edits to installed copies are not preserved — edit the repo, then reinstall.
