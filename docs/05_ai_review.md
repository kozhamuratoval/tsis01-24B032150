# AI workflow and agentic review

## Context given to the agent
Tool: Claude (claude.ai), model Claude Opus 5.5, exchange [ai/exchange-06.md](../ai/exchange-06.md), 2026-12-06.
Context: assignment PDF and submission guide (uploaded at the start of the chat), `docs/requirements.csv` (FR/NFR/US/AC), `AGENTS.md` conventions, and the whole `src/` folder (index.html, css/style.css, js/i18n.js, js/main.js) plus `tests/check_site.py`.
Prompt: "Сделай ревью кода по требованиям, безопасности, доступности и поддерживаемости" (review against requirements, security, accessibility, maintainability).

Method used by the agent: read every source file, grep for risky APIs (`innerHTML`, `eval`, `http://`), compute WCAG contrast ratios for every colour pair, re-run the automated tests after each change.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Focus outline (brown #7a5638) is almost invisible on the dark green header: contrast 1.97:1, WCAG needs ≥ 3:1. Use the light brown #c8a47e in header/footer. | accepted | Verified by measuring the contrast and tabbing through the header; keyboard users could not see focus | src/css/style.css; docs/evidence/review_style.css.diff; T-19 PASS (5.57:1) |
| R-02 | The script that copies Kazakh text into index.html (no-JS fallback) is not in the repository, so a future editor cannot regenerate it. Add it to the repo and document it. | accepted | Maintainability: every tool needed to rebuild the site must be in the repo | tools/fill_kk.js; README.md; AGENTS.md |
| R-03 | Add a Content-Security-Policy (only own scripts/styles/images, no forms, no base-uri) and a referrer policy. | accepted | Defence in depth against injected scripts; site has no inline code so it costs nothing | src/index.html; docs/evidence/review_index_html.diff; T-20 PASS (no CSP violations) |
| R-04 | Replace `Object.hasOwn` (Safari 15.4+) with `Object.prototype.hasOwnProperty.call` for older phones. | accepted | Wider browser compatibility with no downside | src/js/main.js; docs/evidence/review_main.js.diff; T-01…T-04 PASS |
| R-05 | Add `frame-ancestors 'none'` to the CSP meta tag to prevent clickjacking. | corrected | Checked: browsers ignore `frame-ancestors` inside a `<meta>` CSP — it only works as an HTTP header. Kept the CSP meta without it; clickjacking risk accepted as low (static page with no actions, no login) | src/index.html (CSP without frame-ancestors) |
| R-06 | Replace the hand-written translation code with an i18n library (e.g. i18next) or a framework. | rejected | 58 strings and ~80 lines of JS do not justify a dependency, a CDN or a build step; it would add licence and HTTPS-asset risks and conflict with design decision 2 | docs/03_design.md (decisions 1–2) |
| R-07 | Requirement gap: the brief lists "achievements", but the site has none. | accepted (content pending) | Correct finding; AI must not invent achievements, so it stays a known limitation until I provide real facts | submission.json known_limitations |

Summary: 5 accepted (R-01, R-02, R-03, R-04, R-07), 1 corrected (R-05), 1 rejected (R-06). All automated tests pass after the changes (T-01…T-14, T-19, T-20).
