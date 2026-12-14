---
name: competition-eligibility-preflight
description: Verify a competition, hackathon, or contest from its official source before committing time or money. Check Indonesia eligibility, KYC, fees and payment requirements, account requirements, deadlines, submission format, and AI-use rules, then produce a GO / NO-GO decision with reasons. Never claim eligibility before every critical requirement is checked.
version: 2.0.0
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

## v2.0 additions

### Eligible vs excluded vs unverified

- **Excluded**: the official rules explicitly bar the user's country, residency, age, or status. Decision: NO-GO.
- **Eligible**: the official rules explicitly allow the user's situation, or define eligibility in terms the user verifiably meets (e.g. "18+, worldwide except <list>" and Indonesia is not on the list, with residency wording checked). Only this state can support GO.
- **Unverified**: Indonesia simply is not mentioned, the exclusion list could not be read in full, or wording is ambiguous. Absence from a banned list is NOT automatic proof of acceptance when the full rules were not read. Decision: NEEDS VERIFICATION, never GO.
- Record which state applies and the exact quoted wording behind it.

### Residency, citizenship, age, participant status

- Check whether rules key on residency (where you live), citizenship (passport), or tax residency; they are different gates. The AWS Amplify Your Ideas exclusion, for example, keyed on living in listed countries including Indonesia.
- Verify age minimum, student/employee status, professional vs amateur, individual vs team, and any "one entry per person" limit against the user's actual status.
- If a status claim would be needed at finalist verification, it must be true and documentable; never advise misrepresenting residency or status.

### Payout verification for Indonesia

- Confirm the payout method can reach Indonesia: bank transfer (SWIFT/IBAN requirements), PayPal availability, crypto network, gift cards/credits only.
- Check prize-claim requirements: tax forms, ID documents, claim deadline, and whether unclaimed prizes are forfeited.
- Credits-only or region-locked prizes must be valued honestly, not at face value.
- If payout route is not stated in official rules, mark unverified.

### Cost separation

Report three separate figures, never one blended "free":
- **Registration cost**: entry fee, platform fee, later-stage/finalist fees.
- **Operational cost**: accounts, APIs, cloud usage, tools, shipping, travel — what building and submitting actually costs.
- **Prize-claim cost**: verification, tax, transfer fees, or purchases required to receive the prize.
Each figure is verified from official sources or marked unverified. "No purchase necessary" covers entry only, not operations.

### AI, disclosure, originality, IP ownership

- AI use: allowed, banned, or allowed with disclosure — quote the rule. Check whether disclosure must appear in the submission itself.
- Originality: new work only, built during window, prior publication bans, reuse of the user's existing projects.
- IP ownership: who owns the submitted work, what license the organizer receives, whether entry grants perpetual/promotional rights, and open-source requirements.
- If IP terms transfer ownership broadly, flag it as a material condition before GO.

### Evidence record

- Save for every preflight: official competition URL, official rules URL, date checked, and the quoted wording for eligibility, deadline, fees, AI, and IP conclusions.
- Each conclusion in the report cites its evidence URL. A conclusion without a URL is labeled unverified.
- Re-check rules before submission if time has passed; rules pages carry update dates — record the version read.

### GO gate (hardened)

- GO requires every critical requirement verified: eligibility state = eligible, residency/status fit, payout route, all three cost figures, deadline, submission format, AI rules, IP terms.
- Any critical item unverified => NEEDS VERIFICATION with the missing items named. Any hard exclusion => NO-GO.
- GO WITH CONDITIONS is only for user actions (free account creation, approving a stated fee), never for unverified rules.
