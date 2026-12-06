# Agent instructions

## Scope
Personal one-page website of Liana Kozhamuratova (KBTU, Information Systems). Sections: intro, education, subjects, activities, projects, plans, contact, privacy. Languages: kk (default), ru, en. Static site for InfinityFree hosting. No login, no backend, no forms.

## Commands
- Local server: `cd src && python3 -m http.server 8000`
- Tests: `python3 tests/check_site.py http://localhost:8000/` (all must PASS)
- After changing texts: `node tools/fill_kk.js src` (updates the Kazakh fallback in index.html)
- After changing CSS/JS: bump the `?v=N` version in index.html so browsers reload the files

## Conventions
- All visible text goes into `src/js/i18n.js`; every key must exist in kk, ru and en. HTML elements reference it with `data-i18n="key"`.
- Keep the markers: `data-testid="lang-kk|lang-ru|lang-en|menu"` and `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- Insert text only with `textContent`, never `innerHTML`. Keep the Content-Security-Policy meta tag; no inline scripts or styles.
- No external libraries, fonts, CDNs or `http://` URLs. Every image needs `alt`.
- Mobile first; no horizontal scrolling at 375 px.
- Do not invent facts (achievements, project details, grades). Use only facts provided by Liana.
- Never add phone numbers, addresses, grades, documents, student ID or credentials to the site.
- Small commits with meaningful messages.

## Acceptance criteria
See `docs/requirements.csv` (AC-01 … AC-08) and `docs/tests.csv`. A change is done when all tests pass locally and on the deployed HTTPS site.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
