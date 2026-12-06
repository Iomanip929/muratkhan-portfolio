# Muratkhan — personal learning portfolio
A static, three-language portfolio for KBTU Software Engineering TSIS 01. The owner supplied the biography; review all facts and translations before publishing. Previous school name is deliberately omitted for privacy. No private contact details, analytics, login, or contact form. GitHub is the intended professional link; owner should confirm profile privacy and public contact availability.

## Run locally
From the repository root: `python3 -m http.server 8000 --directory site`, then open `http://localhost:8000`.

## Deploy
Run `python3 build_release.py` and upload only `release/index.html` into InfinityFree `htdocs/`. The separate source files remain the maintained version; do not edit the generated release by hand. Do not upload docs, logs or evidence to the website. Check HTTPS, all three languages, anchors and mobile layout. Record the public URL and actual release commit in `evidence/04_Demo_DRAFT.txt`.

## Structure
- `site/index.html`: semantic HTML with English fallback
- `site/assets/content.js`: three translation dictionaries
- `site/assets/app.js`: language switching, metadata and storage
- `site/assets/style.css`: responsive styling
- `docs/`: requirements, design, content review and release checklist
- `diagrams/`: editable Mermaid source
- `tests/`: automated browser checks
- `ai/`: proposed prompts and actual first-generation context
- `evidence/`: test observations and local screenshots

## Checks
Run `python3 tests/static_check.py` (requires beautifulsoup4 and Node.js) before generating the release.
Install Playwright in a local Python environment, then run `python tests/check.py` with a Chromium browser installed (set CHROMIUM_PATH if needed). Manual checks, second browser, independent tester, actual deployment and final reflection must be completed by the student. No third-party runtime code or images are bundled. System fonts and native browser controls are used.
