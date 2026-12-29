# Berkeley GA Funding

Write UC Berkeley Graduate Assembly (GA) grant requests. Prepare student reimbursements. Keep GA money and club money apart.

Built for any UC Berkeley graduate student club (GRSO). Started by the Haas Evening & Weekend MBA Association (EWMBAA).

Works with [`berkeley-callink`](https://github.com/alyeung/berkeley-callink-engage-finance) for CalLink balance checks, form fills, and Excel budgets.

**Need your money back?** Start with the **[3-Step Reimbursement Guide](./REIMBURSEMENT_GUIDELINES.md)**.

## Try It Now

* *"Draft a GA grant request for my club's mixer."*
* *"Can we pay for alcohol and an off-campus venue?"*
* *"Check my receipt PDF and write the email to my treasurer."*

---

## Install

Pick one tool:

```bash
# Works with Claude Code, Antigravity, Gemini CLI, Codex, and Cursor
npx skills add alyeung/berkeley-ga-funding-expenses
```

* **Claude Code:** `/plugin marketplace add alyeung/berkeley-ga-funding-expenses`
* **Antigravity:** `agy plugin install https://github.com/alyeung/berkeley-ga-funding-expenses`
* **Gemini CLI:** `gemini extensions install https://github.com/alyeung/berkeley-ga-funding-expenses`

> **Already installed as `berkeley-ga-funding-expenses`?** Remove the old plugin and reinstall so it picks up the new `berkeley-ga` name.

---

## What It Does

| Part | What it does |
| :--- | :--- |
| [`skills/ga-funding-proposal`](./skills/ga-funding-proposal/SKILL.md) | Drafts GA grant requests. Checks deadlines, food caps, and plant-based bonus rules. |
| [`skills/club-reimbursement-prep`](./skills/club-reimbursement-prep/SKILL.md) | Checks receipts, PDFs, and email drafts. Reviews packets before CalLink approval. |
| [`rules/AGENTS.md`](./rules/AGENTS.md) | Keeps rules active: check who pays first, verify limits, protect private data. |
| [`REIMBURSEMENT_GUIDELINES.md`](./REIMBURSEMENT_GUIDELINES.md) | 3-step student checklist and email template for club finance officers. |
| [`OFFICER_FINANCE_GUIDE.md`](./OFFICER_FINANCE_GUIDE.md) | Officer guide for CalLink roles, Stage 1 → Stage 2 approval, and split bills. |

---

## GA Money vs. Club (MISC) Money

Always ask **which account pays** first.

* **GA Money (Graduate Assembly):** Strict rules apply. No alcohol. No club merch. No gifts. No bottled water. No plastic forks. Events must be open to all UCB grad students. Venues must be in Berkeley. File receipts in **30 days**.
* **Club / MISC Money (Program Office):** Alcohol, merch, gifts, and off-campus venues are **OK** if your board approves them first.
* **Mixed Events:** Put GA items and club/MISC items on separate lines and separate CalLink requests.

---

## 2026–2027 GA Deadlines

Receipts are due on CalLink **30 days** after each event. Fall GA money ends **Dec 31, 2026**. Spring GA money ends **Jun 30, 2027**.

See the full list in [`funding-schedule.md`](./skills/ga-funding-proposal/references/funding-schedule.md).

<details>
<summary>Show all 2026–2027 GA round deadlines</summary>

| Round | Due Date | Decision | Max Grant |
| :--- | :--- | :--- | :--- |
| **Summer** | June 16, 2026 | June 25, 2026 | **$1,500** (**$2,000** plant-based) + **$500** Continuing |
| **September** | August 31, 2026 | September 10, 2026 | **$1,500** (**$2,000** plant-based) + **$500** Continuing |
| **October** | September 15, 2026 | October 1, 2026 | **$500** Continuing |
| **November** | October 20, 2026 | November 5, 2026 | **$500** Continuing |
| **December** | November 17, 2026 | December 3, 2026 | **$500** Continuing |
| **January** | November 17, 2026 | December 3, 2026 | **$1,500** (**$2,000** plant-based) + **$500** Continuing |
| **February** | January 19, 2027 | February 4, 2027 | **$500** Continuing |
| **March** | February 16, 2027 | March 4, 2027 | **$500** Continuing |
| **April** | March 16, 2027 | April 1, 2027 | **$500** Continuing |
| **May** | April 20, 2027 | May 6, 2027 | **$500** Continuing |
| **June** | May 18, 2027 | June 3, 2027 | **$500** Continuing |

</details>

---

## Guides & Examples

* **[2026–27 GA Funding Guide](./skills/ga-funding-proposal/references/2026-27-funding-guide.md)** — Official rules.
* **[Proposal Template](./skills/ga-funding-proposal/references/funding-proposal-template.md)** — Start a new grant request here.
* **[Lessons Learned](./skills/ga-funding-proposal/references/lessons-learned.md)** — Tips from Summer 2026 decisions.
* **[examples/](./examples/)** — Real sample proposals.

---

## Safety Checks

A git hook (`.githooks/pre-commit`) and GitHub CI (`.github/workflows/ci.yml`) block receipts, PDFs, Word docs, spreadsheets, local paths, and personal emails.

```bash
python3 scripts/check_privacy.py
python3 scripts/validate_manifests.py
python3 -m unittest discover -s tests
```

---

## License

* **Code, skills, scripts, and templates:** [MIT License](./LICENSE) — Copyright © 2026 Allan Yeung.
* **Third-party reference text:** The copy of the UC Berkeley Graduate Assembly 2026–27 Funding Guide ([`2026-27-funding-guide.md`](./skills/ga-funding-proposal/references/2026-27-funding-guide.md)) is **not** covered by the MIT License. It belongs to UC Berkeley / the Graduate Assembly and is included here only as a policy reference.
