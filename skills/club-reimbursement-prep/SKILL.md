---
name: club-reimbursement-prep
description: Prepare and validate UC Berkeley student organization out-of-pocket reimbursement packets (GA and internal club/MISC funds). Covers the 3-step student checklist (ASUC DocuSign direct deposit, consolidated receipt + payment proof PDF, email template to club finance approvers), officer Stage 1→2 review in CalLink, and separating GA-funded rules from internal/MISC-funded expenses (where alcohol, merch, and gifts are allowed).
---

# Club Reimbursement Prep

Help UC Berkeley student organization members submit complete reimbursement packets and help officers review them against GA vs. internal club/MISC rules before filing or approving in CalLink.

## Reference Files
* `references/reimbursement-guidelines.md` — 3-step student checklist, ASUC DocuSign link, and email template to your club's finance approvers.
* `references/officer-finance-guide.md` — CalLink roster roles (Financial Requestor vs. ASUC/GA Agent), Stage 1 → Stage 2 review, splitting PRs across accounts, and GA vs. MISC rules.

*(To actually pre-fill a live CalLink Purchase Request in Chrome or check PDF size under 4 MB, hand off to the `callink-purchase-request` skill from `berkeley-callink-engage-finance` if installed.)*

## Workflow

### For Students / Payees (Preparing a Packet)
1. Walk through the **3 steps** from `references/reimbursement-guidelines.md`:
   * **Step 1:** Confirm ASUC Direct Deposit DocuSign form is on file once per year (separate from UCPath / CalCentral).
   * **Step 2:** Verify **1 single PDF** containing both:
     1. Itemized merchant receipt (vendor, date, items, total, **$0 remaining balance**).
     2. Proof of payment (card/bank statement showing name, last 4 digits, date, amount, vendor).
     * Flag disallowed payment methods: cash, Venmo, Zelle, and PayPal cannot be reimbursed.
   * **Step 3:** Generate the pre-filled email template to **the club's finance approvers** (officers who approve proposals and Purchase Requests / ASUC–GA Agents) with all required fields: First/Last Name, Mailing Address, UID, Phone, Email, and one-sentence Reimbursement Description (event name + approximate attendee count).

### For Officers / Board Members (Reviewing a Packet)
1. **Confirm the funding source first:**
   * **GA Funds:** Enforce all GA restrictions — no alcohol, branded merch, gifts, bottled water, or non-compostable cutlery; food cap **$20/grad student + $1/other**; **20% tip cap** (written justification required above 20%); **30-day** submission deadline; **Dec 31 / Jun 30** cutoffs.
   * **Internal Club / MISC Funds (e.g., Program Office / EWMBAA MISC):** Alcohol, branded merch, thank-you gifts, and alumni/selective mixers **are allowed** with board/VP Finance pre-approval. Still verify itemized receipt, payment proof, and no cash/Venmo/Zelle/PayPal.
   * **Split expenses:** If a single receipt contains both GA-eligible items and MISC-only items (e.g., food + alcohol), recommend **two separate PRs** (preferred for separate POs) or explicit split instructions in Question 5 (Special Instructions).
2. **Check payee & self-approval rules:**
   * All payee fields (name, address, phone, email, UID) must match the **student**, not the submitting officer.
   * An ASUC/GA Agent **cannot** advance a Stage 1 PR to Stage 2 if they are the payee.
   * Flag individual contracted services (DJ, photographer, videographer, caterer) — these require a **Payment Voucher + W-9/W-8BEN**, not out-of-pocket reimbursement.
3. **Output a short pass/fix checklist** showing what is ready and exactly what the student or officer needs to fix before submitting or moving to Stage 2.
