# Berkeley GA Funding & Expense Reporting
### Graduate Assembly (GA) Grant Proposals & Student Reimbursements · UC Berkeley

A plugin & skill bundle for **any UC Berkeley graduate student organization (GRSO)** drafting Graduate Assembly (GA) grant requests, separating **GA vs. internal/MISC** spending, and preparing out-of-pocket expense reimbursements. Originally built for the Haas Evening & Weekend MBA Association (EWMBAA).

Pairs cleanly with [`berkeley-callink-engage-finance`](https://github.com/alyeung/berkeley-callink-engage-finance) (which handles CalLink balance audits, Purchase Request pre-fill, and Excel budget reconciliation).

**Looking for reimbursements?** Follow the **[3 Steps to Reimbursement Guidelines](./REIMBURSEMENT_GUIDELINES.md)**.

---

## Install as a Plugin / Skill

Works with **Claude Code**, **Antigravity**, **Gemini CLI**, **Codex**, or **Cursor**:

```bash
# Universal (Cursor, Codex, Claude Code, Antigravity, Gemini CLI)
npx skills add alyeung/berkeley-ga-funding-expenses
```

* **Claude Code:** `/plugin marketplace add alyeung/berkeley-ga-funding-expenses`
* **Antigravity:** `agy plugin install https://github.com/alyeung/berkeley-ga-funding-expenses`
* **Gemini CLI:** `gemini extensions install https://github.com/alyeung/berkeley-ga-funding-expenses`

---

## What's Inside

| Component | What it does |
| :--- | :--- |
| [`skills/ga-funding-proposal`](./skills/ga-funding-proposal/SKILL.md) | Drafts and reviews GA proposals, matches deadlines, checks $20/$1 food caps and plant-based bonuses, and splits GA-eligible vs. MISC-only lines. |
| [`skills/ewmba-reimbursement-prep`](./skills/ewmba-reimbursement-prep/SKILL.md) | Walks students through the 3-step checklist and checks officer PR packets against GA vs. MISC rules. |
| [`rules/AGENTS.md`](./rules/AGENTS.md) | Always-on guardrails: check funding source first (GA vs. MISC), verify caps in the guide, protect login/privacy. |
| [`REIMBURSEMENT_GUIDELINES.md`](./REIMBURSEMENT_GUIDELINES.md) | Student-facing 3-step reimbursement checklist and email template to your club's finance approvers. |
| [`OFFICER_FINANCE_GUIDE.md`](./OFFICER_FINANCE_GUIDE.md) | Officer guide for CalLink roster roles, Stage 1 → Stage 2 approvals, and GA vs. MISC rules. |

---

## GA vs. EWMBAA MISC Funds (Important!)

Always check which account is paying before flagging an item:

* **GA Funds (Graduate Assembly):** Strict rules apply — *no* alcohol, branded merch, thank-you gifts, bottled water, non-compostable cutlery, or alumni/selective-only events. Receipts due within **30 days**; hard cutoffs are **Dec 31** (Fall) and **Jun 30** (Spring).
* **EWMBAA MISC Funds (Program Office / Internal Club Reserves):** **Alcohol, branded merch, thank-you gifts, and alumni/selective mixers ARE allowed** when funded from MISC reserves, subject to EWMBAA Executive Board / VP of Finance pre-approval.
* **Mixed events:** Keep GA-eligible and MISC-only items on separate budget lines and separate CalLink Purchase Requests.

---

## GA Funding Proposal Schedule (2026-2027)

See full table in [`skills/ga-funding-proposal/references/funding-schedule.md`](./skills/ga-funding-proposal/references/funding-schedule.md). Receipts are due on CalLink within **30 days** of the event date.

| Round | Proposal Deadline | Decisions Announced | Max Funding & Limits | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Summer** | June 16, 2026 | June 25, 2026 | **$1,500** Large Project (**$2,000** if Plant-Based) + **$500** Continuing | Events June 30 – Sept 12. |
| **September** | August 31, 2026 | September 10, 2026 | **$1,500** Large Project (**$2,000** if Plant-Based) + **$500** Continuing | Large-Project Funding available. |
| **October** | September 15, 2026 | October 1, 2026 | **$500** Continuing | |
| **November** | October 20, 2026 | November 5, 2026 | **$500** Continuing | |
| **December** | November 17, 2026 | December 3, 2026 | **$500** Continuing | |
| **January** | November 17, 2026 | December 3, 2026 | **$1,500** Large Project (**$2,000** if Plant-Based) + **$500** Continuing | Early deadline for Spring Large Projects. |
| **February** | January 19, 2027 | February 4, 2027 | **$500** Continuing | |
| **March** | February 16, 2027 | March 4, 2027 | **$500** Continuing | |
| **April** | March 16, 2027 | April 1, 2027 | **$500** Continuing | |
| **May** | April 20, 2027 | May 6, 2027 | **$500** Continuing | |
| **June** | May 18, 2027 | June 3, 2027 | **$500** Continuing | |

---

## References & Examples

* **[2026-27 GA Funding Guide](./skills/ga-funding-proposal/references/2026-27-funding-guide.md)** — Official policy manual.
* **[Funding Proposal Template](./skills/ga-funding-proposal/references/funding-proposal-template.md)** — Master template optimized for GA compliance.
* **[Summer 2026 Lessons Learned](./skills/ga-funding-proposal/references/lessons-learned.md)** — Takeaways from real GA round decisions.
* **[examples/](./examples/)** — Real proposal examples (`WE_LAUNCH_FUNDING_PROPOSAL.md`, `RELAUNCH_FUNDING_PROPOSAL.md`, `DECEMBER_GALA_FUNDING_PROPOSAL.md`, `LESSONS_LEARNED.md`).

---

## Repo Safety Checks

A pre-commit hook (`.githooks/pre-commit`) and GitHub Actions CI (`.github/workflows/ci.yml`) automatically guard against accidental uploads of receipts, spreadsheets, PDFs, Word docs, hardcoded local paths, or personal email addresses.

```bash
# Run manually anytime
python3 scripts/check_privacy.py
python3 scripts/validate_manifests.py
python3 -m unittest discover -s tests
```

---
*Created by Allan Yeung, VP of Finance*
