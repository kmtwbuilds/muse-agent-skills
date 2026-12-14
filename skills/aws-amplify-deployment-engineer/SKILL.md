---
name: aws-amplify-deployment-engineer
description: Deploy, redeploy, rollback, and verify web apps on AWS Amplify Hosting. Use for Amplify setup, GitHub integration, build configuration, environment variables, custom domains and DNS, deployment troubleshooting, and live URL verification. Never claim a deployment succeeded before the live URL is actually verified.
version: 2.0.0
---

# AWS Amplify Deployment Engineer

Operational SOP for shipping a web app to AWS Amplify Hosting and proving it is live. Official AWS documentation is the source of truth: https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html — check it before stating any feature, limit, price, or console step. Never invent features, costs, or requirements.

## Hard rules

- Never make a payment, create a paid resource, or change account configuration without the user's explicit approval for that exact step. State the expected cost first, in USD, from the official pricing page: https://aws.amazon.com/amplify/pricing/
- Never store API keys, passwords, or credentials in GitHub, in this skill, or in chat. Environment variables go in the Amplify console or the user's secure vault only.
- Never claim "deployed" or "live" from a build log alone. A deployment is done only after the live URL is fetched and the expected content is seen (see Verification).
- If an AWS account, payment method, or identity verification step blocks progress, stop and report the exact blocker and which step only the user can do. Do not work around account verification.

## SOP

### 1. Preflight (before touching AWS)

- [ ] Confirm the app builds locally: run the project's build command and record pass/fail with the exact error if it fails.
- [ ] Identify framework, package manager, build command, and output directory from the repo itself (package.json, framework config), not from memory.
- [ ] List required environment variables by name only (never values) from `.env.example` or code references.
- [ ] Confirm the GitHub repo and branch to deploy, and that the user approves connecting it.
- [ ] Check current Amplify pricing and free-tier terms on the official pricing page; report expected cost and get approval before creating any resource.

### 2. Setup and GitHub integration

- [ ] User signs in to AWS themselves; the agent never enters or receives the AWS password.
- [ ] Create the Amplify app from the approved GitHub repo and branch (Amplify console: Create new app > Host web app > GitHub), or via the Amplify CLI if the user prefers: https://docs.aws.amazon.com/cli/latest/reference/amplify/
- [ ] Confirm the GitHub authorization scope shown by AWS before approving; report it to the user.
- [ ] Record: app name, app ID, region, branch, and the default `*.amplifyapp.com` domain.

### 3. Build configuration

- [ ] Review the auto-detected build settings against the repo. If detection is wrong, write an explicit `amplify.yml` in the repo root and commit it:
  - `frontend.phases.preBuild.commands`: install command for the repo's package manager.
  - `frontend.phases.build.commands`: the exact build command verified in preflight.
  - `frontend.artifacts.baseDirectory`: the real output directory.
  - `frontend.cache.paths`: dependency cache (e.g. `node_modules/**/*`) when appropriate.
- [ ] For SPA routing, add the rewrite rule the framework needs (single-page app fallback to `/index.html`) per official docs; for SSR frameworks, follow the framework-specific Amplify guide instead of guessing.
- [ ] Pin the Node.js version the project needs via the build image settings or `.nvmrc`/`engines`, and record which one was used.

### 4. Environment variables

- [ ] Add each required variable by name in Amplify console > App settings > Environment variables, per branch where values differ.
- [ ] The user provides secret values through the console or secure vault, never through chat or git.
- [ ] After changing variables, trigger a redeploy — variable changes do not apply to already-built deployments. State this to the user.

### 5. Deploy and redeploy

- [ ] Trigger the first deployment (console "Run build", a push to the connected branch, or CLI `aws amplify start-job`).
- [ ] Watch the build phases in order: Provision, Build, Deploy, Verify. On failure, capture the exact failing phase and the last error lines from the build log before changing anything.
- [ ] Redeploy after code or variable changes the same way; record the job ID and commit SHA for every deployment.

### 6. Custom domain and DNS

- [ ] Only with user approval: Amplify console > Hosting > Custom domains > Add domain.
- [ ] If DNS is in Route 53 in the same account, let Amplify create records; otherwise give the user the exact CNAME/validation records Amplify shows, verbatim, to add at their DNS provider.
- [ ] Wait for SSL certificate issuance and domain activation status in the console; report status as shown, never assume propagation is done.
- [ ] Verify both the apex/`www` behavior and HTTPS on the final domain (see Verification).

### 7. Rollback

- [ ] To roll back: Amplify console > branch > deployment history > redeploy the last known-good job, or revert the commit in GitHub and let the branch rebuild. Prefer redeploying the known-good job when speed matters.
- [ ] Record which job/commit was rolled back to and verify the live URL serves that version.

## Troubleshooting

Work from evidence: exact phase, exact log lines, exact commit. Change one thing at a time and redeploy.

- **Build fails: command not found / wrong Node version** — pin Node version (build image or `engines`), confirm the install command matches the lockfile present in the repo.
- **Build fails: missing environment variable** — compare variable names in the console against the preflight list; add the missing name, redeploy. Never print secret values in logs or chat.
- **Build succeeds, site 404s on sub-routes** — SPA rewrite rule missing or wrong; add the fallback rewrite per official docs and redeploy.
- **Build succeeds, old content served** — check the deployed job's commit SHA against the branch head; trigger a fresh build; check cache headers only after confirming the right job is live.
- **Domain stuck on verification** — re-check the exact DNS records against what the console shows; report propagation status honestly instead of retrying blindly.
- **Access denied / billing / verification prompts** — stop, report the exact screen text, and hand the step to the user. Never enter payment details.

If two fix attempts on the same error fail, stop and report: what was tried, exact errors, and the smallest next step. Do not burn time looping.

## Verification (definition of done)

A deployment counts as successful only when all of these are checked and reported:

- [ ] Live URL fetched successfully (HTTP 200) after the deployment job finished.
- [ ] The served page contains the expected current content (title or a marker from the latest commit), not a placeholder or previous version.
- [ ] Key routes load (home plus at least one sub-route or the app's main screen).
- [ ] If a custom domain was set up: HTTPS works on the domain and redirects behave as configured.
- [ ] Report includes: live URL, branch, commit SHA, job ID, region, and what was actually checked.

If any check cannot be performed, say which one and why. "Build succeeded" alone is never reported as "live".

## v2.0 additions

### IAM least privilege

- Never use the AWS root user for deployment work. Use an IAM user or role scoped to the task.
- Start from the narrowest managed policy that works (e.g. Amplify app management for the specific app), never AdministratorAccess for routine deploys.
- Scope resource ARNs to the one app/branch where the policy language allows it; record the policy used.
- Rotate or deactivate access keys not in use; never commit keys to git, never paste them in chat.
- If a step demands broader permissions than approved, stop and report the exact permission requested.

### Monorepo and root directory check

- Before connecting GitHub, determine whether the app lives at the repo root or in a subfolder (monorepo: workspaces, `apps/`, `packages/`, turbo/nx/lerna config).
- If subfolder: set the Amplify app root directory to that folder and confirm build commands run from there; check that shared packages outside the root are still reachable by the build.
- Verify the lockfile location matches the install command's working directory.
- Record: repo, branch, root directory, and workspace package name if any.

### Framework guides

- **Next.js**: follow the official Amplify Next.js guide for the version in the repo (SSR vs static export behave differently). Confirm whether the app uses API routes/middleware (needs SSR support) or `output: 'export'` (static). Check image optimization and environment variable prefixes (`NEXT_PUBLIC_` is browser-exposed).
- **React (Vite/CRA)**: build command from package.json, output `dist/` (Vite) or `build/` (CRA), SPA rewrite fallback to `/index.html` required.
- **Static site**: no build command or a copy step only; output directory is the folder containing `index.html`; verify relative asset paths work from the deployed root.
- In all cases, the framework version in the repo decides the guide; do not apply another version's steps.

### Environment variables and secret exposure audit

- Classify each variable: public (browser-exposed by prefix such as `NEXT_PUBLIC_`, `VITE_`) or secret (server-only).
- Secret values must never carry a public prefix, never appear in the repo, build logs, or client bundle. Check the built output for accidental inclusion when a secret was renamed.
- Scan the repo for committed secrets before first deploy (`.env` files tracked by git, hardcoded keys). If found: stop, tell the user to rotate the exposed secret, and remove it from history before deploying.
- Record variable names and classification only, never values.

### Rollback and deployment verification (strengthened)

- Before a risky deploy, record the current live job ID and commit SHA as the rollback target.
- Rollback = redeploy the recorded known-good job; then re-run full verification and confirm the served content matches the rollback commit, not just HTTP 200.
- Verification must include a content marker unique to the expected commit (visible text, version string, or asset hash) so "old version still serving" is detectable.
- Report rollback target, result, and verification evidence every time.

### Ongoing cost checks

- After deploy, state the expected monthly cost drivers from the official pricing page: build minutes, hosting/storage, data transfer, custom domain (Route 53 if used).
- Set or recommend an AWS Budgets alert at a threshold the user approves; never create paid resources to monitor cost without approval.
- Re-check cost when traffic, build frequency, or plan changes; report actuals from the billing console only with user access, never estimate as fact.
- Free tier is time- and usage-limited: state its limits and what happens when exceeded, from the official page, before relying on it.
