# Release checklist — not yet completed

## Current state
Initial static implementation generated from student-supplied profile and baseline. Source-level checks in evidence/static_results.json are actual observations. Chromium browser execution was blocked by environment policy (ERR_BLOCKED_BY_ADMINISTRATOR), so no browser results or screenshots have been fabricated. Run tests/check.py on your own device; optional automated script requires Python Playwright and Chromium. Confirm all translations manually.

## Manual evidence to collect
1. Desktop EN, KK, RU screenshots; mobile EN, KK, RU screenshots; show browser URL for hosted evidence.
2. All navigation links, keyboard Tab and Enter, visible focus, storage persistence, second browser, GitHub profile link availability and privacy settings.
3. Ask one other person to use the site. Record actual device/browser, tasks, observations, defects and corrections; no unnecessary identity details.
4. Obtain teacher feedback if available; do not label self-review as teacher supervision. Record actual changes after each checkpoint.
5. Ask Claude or Gemini to independently inspect the current files and requirement IDs. Save complete prompt and response, verify findings, document at least 3 accepted, 1 corrected, 1 rejected suggestions with rationale and actual evidence. No invented findings.
6. Commit baseline then implementation, tested corrections and release. Tag final release. Deploy site/ contents via InfinityFree htdocs, check HTTPS and actual hosted features.
7. Fill 01_Report.pdf, 03_AI_Evidence.pdf and 04_Demo.txt only with verified findings. Reflection 400–600 words written from actual experience. Check teacher's additional formatting instructions before submitting.

## Current limitations / decisions
Previous school name omitted for privacy; assignment requests prior school, so disclose omission in report and ask teacher if necessary. PP1/PP2 expansions and award translations are draft interpretations to confirm. GitHub profile is supplied by student, not externally verified. No login or forms; not applicable to form validation, not a passed form test. No personal photographs or certificates. Actual teacher approval and external review are pending.
