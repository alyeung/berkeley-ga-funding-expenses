# Code Review Style Guide — berkeley-ga-funding-expenses

This is a **public, reusable** plugin and skill repository for UC Berkeley Graduate Assembly (GA) grant requests and student organization expense reimbursements.

## Review Focus
Flag only real bugs, security/privacy risks, policy errors, or broken invariants:
- **Public-repo privacy (CRITICAL):** Flag any real student/officer names, personal emails, club-specific internal email aliases, UIDs, receipts, bank statements, chartstrings, CalLink request IDs, or hardcoded local paths. Only official GA/ASUC office emails belong here.
- **GA vs. internal/MISC funding rules:** Flag blanket bans on alcohol, branded merch, or thank-you gifts that omit the funding source distinction. Those items are disallowed under **GA funding**, but **allowed** under internal/Program Office **MISC** funds with board pre-approval. Keep **venue location rules** separate: GA allows venues within **2 miles of campus** (rare exemptions farther away), whereas MISC funds cover any on- or off-campus venue with board approval.
- **GA policy accuracy:** Verify caps and deadlines against `skills/ga-funding-proposal/references/2026-27-funding-guide.md` and `funding-schedule.md` ($20/grad student food cap, $1/other, 30-day receipt deadline, Dec 31 / Jun 30 hard cutoffs, open-access wording).
- **Security & authentication safety:** Flag any instructions or code that ask for, save, log, or bypass campus SSO/CalNet passwords, Duo 2FA codes, cookies, or session tokens.
- **Skill & manifest validity:** Flag broken `SKILL.md` frontmatter, invalid `plugin.json` / `gemini-extension.json` fields, version mismatches across the 3 manifests, or skills that point outside their own directory (breaking `npx skills add`).

## Skip
- Do not comment on formatting, minor prose preferences, or markdown whitespace.
- Do not suggest adding heavy dependencies or frameworks for simple scripts.
