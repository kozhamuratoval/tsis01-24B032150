# Testing, security and quality

Traceability (every AC → test → result): [tests.csv](tests.csv).

| AC | Test | Result |
| --- | --- | --- |
| AC-01 | T-01 | PASS |
| AC-02 | T-02 | PASS |
| AC-03 | T-05 | PASS |
| AC-04 | T-07 | PASS |
| AC-05 | T-08 | PASS |
| AC-06 | T-04 | PASS |
| AC-07 | T-06 | PASS |
| AC-08 | T-09 | PASS |

## Automated checks
Script: `tests/check_site.py` (Python + Playwright, Chromium). Run on 2026-12-06 against a local server (`python3 -m http.server` in `src/`): 14 / 14 PASS. Raw output: `docs/evidence/automated_results.json`; screenshots `docs/evidence/desktop_*.png`, `t07_mobile_375.png`, `mobile_ru_full.png`.

Covered: three-language switching and `<html lang>`, persistence, content of required sections, 375 px layout and menu, markers, meta tags and alt text, links / insecure assets / JS errors, privacy (no phone), secrets scan, translation key completeness.

The same script must be run again against the deployed HTTPS URL (see 06_deployment.md).

## Manual user testing
- **Date:** 2026-12-06
- **Tester:** a family member (my sister), not involved in building the site
- **Device:** iPhone 15 Pro, mobile browser, deployed site https://24b032150.gt.tc/
- **Tasks:** switch between KK / RU / EN, open the menu, find education, projects and contact
- **Result:** everything worked, no remarks (test T-17, PASS)
- **My own mobile check:** iPhone, EN and RU, menu, Contact and Privacy sections — no horizontal scrolling (T-16, screenshots `docs/evidence/deployed_mobile_*.png`)

## Defects and corrections
| ID | Defect | Found by | Correction |
| --- | --- | --- | --- |
| D-01 | SVG favicon contained an `http://` namespace URL, which a simple scan for insecure URLs could flag | Self-review of generated files | Favicon removed (commit "Remove favicon with http namespace") |
| D-02 | Wrong faculty name "School of Information Systems and Engineering" in all three languages | Liana, checking the deployed site | Changed to "School of Information Technology and Engineering (SITE)" in kk / ru / en (src/js/i18n.js, src/index.html); re-uploaded to hosting; T-06 re-run PASS |
| D-03 | After re-upload the hosted site still showed the old faculty name (browser/hosting cache of js/i18n.js) | Liana, Safari on deployed site | Added version query to assets (`css/style.css?v=2`, `js/i18n.js?v=2`, `js/main.js?v=2`) in src/index.html so browsers load the new files; re-uploaded |

## HTTPS, input validation, secrets, authentication, failure handling, backup
- **HTTPS:** site is served from the InfinityFree subdomain over HTTPS; all links (LinkedIn) are https; no external assets (T-12).
- **Input validation:** the only input is the `?lang=` URL parameter; it is accepted only if it is one of `kk`, `ru`, `en`; text is inserted with `textContent`, never `innerHTML`, so no script injection.
- **Secrets:** no passwords, keys or test logins in the repository (T-13); hosting credentials stay only in the InfinityFree account.
- **Authentication:** none (`has_auth: false`), so no login threat model is needed; no private content is published.
- **Failure handling:** if JavaScript fails the static HTML still shows Kazakh content; if localStorage is blocked the language still switches (try/catch).
- **Backup:** full source in the public GitHub repository and tag `v1.0`; hosting can be restored by re-uploading `src/`.
