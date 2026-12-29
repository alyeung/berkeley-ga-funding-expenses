# Contributing

Thanks for helping keep UC Berkeley GA funding and CalLink reimbursement guidance accurate for all GRSOs!

## Before Opening a PR
1. Keep everything **generic and reusable** — no personal emails, club-specific officer aliases, UIDs, receipts, PDFs, Word docs, or spreadsheets.
2. Keep **GA vs. internal/MISC** funding rules distinct (alcohol, branded merch, and gifts are disallowed under GA funds, but allowed under internal/Program Office MISC funds with board pre-approval).
3. Run the local checks (also enforced by `.githooks/pre-commit`):
   ```bash
   python3 scripts/check_privacy.py
   python3 scripts/validate_manifests.py
   python3 -m unittest discover -s tests -v
   ```
4. If bumping the plugin version, update all 3 manifests together: `plugin.json`, `gemini-extension.json`, and `.claude-plugin/marketplace.json`.

## Updating Annual GA Policy
Each academic year, update:
- `skills/ga-funding-proposal/references/2026-27-funding-guide.md` (rename when updating to a new year)
- `skills/ga-funding-proposal/references/funding-schedule.md`
- `README.md` deadline table
