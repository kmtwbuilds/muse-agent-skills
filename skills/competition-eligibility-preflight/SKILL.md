---
name: competition-eligibility-preflight
description: Verify a competition, hackathon, or contest from its official source before committing time or money. Check Indonesia eligibility, KYC, fees and payment requirements, account requirements, deadlines, submission format, and AI-use rules, then produce a GO / NO-GO decision with reasons. Never claim eligibility before every critical requirement is checked.
version: 1.0.0
---

# Competition Eligibility Preflight

Run this before building, registering, paying, or promising anything for a competition. The organizer's official page and official rules are the only source of truth. Aggregators, catalogs, social posts, and search snippets are leads, never evidence. Never invent prizes, deadlines, eligibility, or requirements.

## Hard rules

- Never claim the user is eligible until every critical requirement below is checked on the official source. Unchecked means "unverified", stated plainly.
- Never pay an entry fee, create a paid account, complete KYC, or submit anything during preflight. Preflight is read-only; those steps need separate explicit approval.
- Never store credentials, ID documents, or payment details anywhere during this process.
- An empty search is not proof a competition or rule does not exist. Dig one step deeper or ask the user for the official link.

## SOP

### 1. Find the official source

- [ ] Locate the organizer's own competition page and its official rules/terms page. Record both URLs.
- [ ] If only aggregator pages exist, say so and treat every figure as unverified until the official page is found.
- [ ] Note the date checked. Rules change; a stale copy is unconfirmed.

### 2. Eligibility

- [ ] Country: is Indonesia explicitly eligible, or is it absent from an exclusion list? Quote the exact wording. "Worldwide" with exclusions must be checked against the exclusion list.
- [ ] Age, student status, employment, and team-size requirements (solo allowed? minimum team?).
- [ ] Residency vs citizenship wording, if the rules distinguish them.
- [ ] Prior-work rules: must the project be new, built during the window, or can existing work be entered?

### 3. Money and identity gates

- [ ] Entry fee: free, or exact amount in USD. Any later-stage fee (finalist fee, platform fee) counts — read the full rules, not just the headline.
- [ ] Payment method required to enter or to receive prizes (card, PayPal, crypto wallet, bank transfer). Flag if a credit card is required just to create the account.
- [ ] KYC/identity verification: required to enter, only to claim prizes, or not at all? Which documents?
- [ ] Prize payout route and currency, and whether it can actually reach an Indonesian entrant.

### 4. Account and platform requirements

- [ ] Accounts needed (organizer platform, Devpost, GitHub, cloud provider, wallet) and whether each is free to create.
- [ ] Any account that requires a payment method, phone verification, or regional availability check — verify the service is available in Indonesia.
- [ ] Required tools, APIs, or sponsor products, and whether their free tiers cover the build.

### 5. Deadline and submission format

- [ ] Exact deadline with timezone, converted to WIB (Asia/Jakarta). Registration deadline and submission deadline are often different — record both.
- [ ] Submission artifacts: repo (public/private), demo video length, live URL, article, deck, pitch. List each with its constraints.
- [ ] Judging criteria and who judges, if published. Number of paid places and prize split, if published; if not published, say so instead of estimating.
- [ ] Field size if the official page shows it; otherwise state it is not published.

### 6. AI-use rules

- [ ] Are AI coding assistants and generated content allowed, restricted, or required to be disclosed?
- [ ] Any originality, licensing, or open-source requirement for submitted code.
- [ ] Any rule that the entrant must be human-only, or that disqualifies agent-built entries.

### 7. Fit check (against the user's reality)

- [ ] Runnable with the user's current devices and accounts, or what exactly is missing.
- [ ] Skill match: what the build needs vs what the user/agent already can do; name the gap honestly.
- [ ] Time cost to a minimal submittable version vs the deadline.
- [ ] Closest-to-payout honesty: paid places, likely field, and whether this is worth it compared with lanes already running.

## Decision output

End every preflight with exactly one decision, in this shape:

```
DECISION: GO / NO-GO / GO WITH CONDITIONS
Competition: <name> — <official URL>
Checked: <date>
Deadline: <date time WIB> (registration: <...>, submission: <...>)
Prize: <total, split, paid places — or "not published">
Eligibility (Indonesia): <verified wording / unverified>
Gates: fee <...>, KYC <...>, card <...>, accounts <...>
Submission: <artifacts required>
AI rules: <allowed / restricted / disclosure>
Blockers: <none, or each blocker named>
Reasons: <2-4 lines, evidence-based>
Next step if GO: <smallest concrete step>
```

- **GO** only when eligibility, gates, deadline, and submission format are all verified and fit.
- **NO-GO** when a hard blocker exists: Indonesia excluded, student-only when the user is not a student, mandatory paid step the user has not approved, deadline already passed, or a required service unavailable in Indonesia.
- **GO WITH CONDITIONS** when the only open items are user actions (create free account, approve a fee, provide KYC) — name each condition; the decision becomes GO only after the user confirms them.

## Error handling

- **Official page blocked or not loading**: report it as unverified, try the rules page or organizer's linked pages once, then ask the user for the link. Never fill gaps from an aggregator.
- **Sources disagree** (aggregator vs official, or two official pages): the official rules page wins; state the discrepancy and which figure was used.
- **Rules silent on a critical point** (e.g. Indonesia not mentioned): mark unverified, do not assume eligibility, and list it as a condition or blocker depending on risk.
- **Deadline ambiguity** (no timezone): state the ambiguity, convert using the organizer's stated timezone if any, and flag the risk instead of guessing.

## Success criteria

Preflight is complete when: the official source and rules URLs are recorded, every checklist section is answered or explicitly marked unverified, and a GO / NO-GO / GO WITH CONDITIONS decision with reasons is delivered. Anything less is a partial report and must be labeled as such.
