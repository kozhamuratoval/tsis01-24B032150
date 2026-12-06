---
id: 6
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: review
---
## Prompt summary
Asked Claude to act as a review agent and check the code against the requirements, security, accessibility and maintainability.

## Exact prompt
```
Сделай ревью кода по требованиям, безопасности, доступности и поддерживаемости
```
Context available to the agent: assignment PDFs, requirements.csv, AGENTS.md, all files in src/ and tests/.

## Complete response
Ревью готово: 7 замечаний, по условию нужно минимум 3 принятых, 1 исправленное и 1 отклонённое. Исправления я применил, все тесты проходят. Таблица лежит в `docs/05_ai_review.md`.

| ID | Замечание | Решение |
|---|---|---|
| R-01 | **Обводка фокуса почти не видна в тёмной шапке**: контраст 1,97:1 при норме ≥ 3:1. Заменил цвет, стало 5,57:1 | принято |
| R-02 | Скрипт, который вставляет казахский текст в HTML, лежал вне репозитория. Перенёс его в `tools/fill_kk.js` и описал в README | принято |
| R-03 | Добавил Content-Security-Policy, чтобы на сайте выполнялись только свои скрипты, и политику referrer | принято |
| R-04 | `Object.hasOwn` не работает на старых iPhone. Заменил на совместимый вариант | принято |
| R-05 | Предложение защититься от clickjacking через `frame-ancestors` в meta. **Проверка показала, что браузеры его там игнорируют**, поэтому CSP оставлен без этой директивы | исправлено |
| R-06 | Заменить свой код переводов библиотекой i18next. Для 58 строк это избыточно: лишняя зависимость и CDN | отклонено |
| R-07 | В задании есть «achievements», а на сайте их нет. Выдумывать нельзя, поэтому записано как ограничение | принято (ждёт данных) |

Добавлены тесты T-19 (видимость фокуса) и T-20 (CSP), оба PASS. Всего теперь 20 тестов. Записан exchange-06, все 6 ИИ-обменов есть.

[Tool log: WCAG contrast computed for 11 colour pairs (focus outline on header = 1.97:1, the only failure); grep for innerHTML/eval/http:// (none); fixes applied; tests 14/14 PASS; console checked — no CSP violations; focus outline colour verified rgb(200,164,126).]

## Output used
R-01 (visible focus in header), R-02 (tools/fill_kk.js in repo), R-03 (Content-Security-Policy + referrer policy), R-04 (compatibility fix), R-05 corrected version of the CSP, R-07 recorded as limitation.

## Problems found
- R-05: the first idea (frame-ancestors in a meta CSP) would not work — browsers ignore it in meta tags.
- R-06: suggestion to use an i18n library was rejected as over-engineering for this site.
- I checked the findings myself: tabbed through the header to see the focus outline, and accepted the decisions in docs/05_ai_review.md.

## Changes made
Applied R-01–R-04 in src/, assets version bumped to `?v=4`, site re-uploaded (site-v4.zip). Added tests T-19 and T-20.

## Verification sources
WCAG 2.2 non-text contrast (≥ 3:1) and computed ratios; browser console with no CSP violations; tests/check_site.py 14/14 PASS; T-19, T-20 PASS.
