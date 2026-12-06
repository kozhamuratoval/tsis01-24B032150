# TSIS #01 personal website

## Student
Liana Kozhamuratova · 24B032150 · KBTU, Information Systems, 3rd year · group Tue, 13 - 16

## Links
- Website: https://24b032150.gt.tc/ (InfinityFree, HTTPS)
- Repository: https://github.com/kozhamuratoval/tsis01-24B032150
- Vibe-coding platform: Claude (claude.ai), model Claude Opus 5.5 — shared chat: https://claude.ai/share/d609bbb1-59fc-40ec-970d-39548c6ac6a0

## Scope
One-page personal website in Kazakh, Russian and English: introduction, education, completed subjects, hobbies and activities, projects and experience, future plans, contact (LinkedIn) and privacy statement. Static HTML/CSS/JS, no login, no backend, no cookies.

## How to run
```bash
cd src
python3 -m http.server 8000        # open http://localhost:8000/
```
Automated checks (needs `pip install playwright && playwright install chromium`):
```bash
python3 tests/check_site.py http://localhost:8000/
python3 tests/check_site.py https://<deployed-site>/
```
After editing texts in `src/js/i18n.js`, refresh the Kazakh fallback text in index.html:
```bash
node tools/fill_kk.js src
```
Rebuild the PDFs from the Markdown sources:
```bash
python3 tools/build_pdfs.py
```
Deploy: upload the contents of `src/` into `htdocs/` on InfinityFree (File Manager or FTP).

## Repository map
```
src/            website files (uploaded to htdocs)
  index.html    structure and markers
  css/style.css styles
  js/i18n.js    all texts in kk / ru / en
  js/main.js    language switching, mobile menu
tests/          automated Playwright checks
tools/          fill_kk.js (Kazakh fallback in index.html), build_pdfs.py (01_Report.pdf, 03_AI_Evidence.pdf)
docs/           requirements, privacy, design, testing, AI review, deployment, reflection, checkpoints
docs/diagrams/  Mermaid sources, sitemap, wireframes
docs/evidence/  screenshots, initial prompt, first output, test results
ai/             AI exchanges
submission/     01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
