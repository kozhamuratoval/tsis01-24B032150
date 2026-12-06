---
id: 2
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary
Gave personal facts (year, major, school, hobbies, subjects, skills, projects, plans, LinkedIn, group, theme green/brown) and asked Claude to generate the website and documentation from the requirements and template.

## Exact prompt
```
3 course, Liana Kozhamuratova, Information Systems, School of Informational Systems and Engineering
School : Abay school in Kyzylorda
Hobbies: yoga, swimming, and playing games, walking outside
Achievements: will give later, don't remember
4-6 classes: discrete math, programming 1, 2, calculus 1,2, OOP,  web-development
skills: TypeScript, Python, Swift. Projects: Web Analyzer project done in NFactorial Incubator, worked as iOS developer in Selana.nl
Plans: continue working as iOS dev
Contacts: https://www.linkedin.com/in/liana-kozhamuratova-317348225/ 
Group: Tue, 13-16
Theme: green and brown
```
Also saved in docs/evidence/initial_prompt.md.

## Complete response
Сайт и основная документация готовы, всё в архиве **tsis01-24B032150.zip**. Сайт в зелёно-коричневой теме, на казахском, русском и английском языках. Я прогнал 14 автоматических тестов в браузере, все прошли: переключение языков, экран 375 px, мобильное меню, обязательные `data-testid`/`data-section`, ссылки, приватность, поиск секретов. Скриншоты лежат в `docs/evidence/`.

**Что уже заполнено:** сайт в `src/`; требования (11 FR, 7 NFR, 8 US, 8 AC, две итерации); 14 тестов; 3 диаграммы, карта сайта и вайрфреймы; приватность, дизайн с 3 решениями и компромиссами; `README`, `AGENTS`, `LICENSES`, `submission.json`; первый промпт и первый результат; exchange-01 и 02.

**Проверь сразу:**
- Твой факультет в KBTU. Ты написала «School of Information Systems and Engineering», но официально он, кажется, называется **School of Information Technology and Engineering (SITE)**. Если так, поправь в `src/js/i18n.js` во всех трёх языках.
- Казахский текст и написание фамилии: «Қожамұратова» по-казахски, «Кожамуратова» по-русски.

**Что дальше, по порядку:**
1. **InfinityFree:** зарегистрируйся, создай поддомен, загрузи **содержимое** папки `src/` в `htdocs` и включи SSL. Пришли мне URL.
2. **GitHub:** создай публичный репозиторий `tsis01-24B032150` и загрузи файлы в 4–5 заходов через Add file → Upload files.
3. **Ещё 4 ИИ-обмена**, по одному сообщению на каждый этап: testing, debugging, refactoring, review.
4. **Сама:** протестируй сайт с одним человеком, заполни `08_checkpoints.md` только реальными проверками преподавателя и допиши свою оценку в exchange-файлах.
5. **В конце я соберу** `01_Report.pdf`, `03_AI_Evidence.pdf` и `05_presentation.pptx`.

[Attached by Claude: tsis01-24B032150.zip — generated files src/index.html, src/css/style.css, src/js/i18n.js, src/js/main.js, tests/check_site.py, docs/*, ai/exchange-01..02.md. Tool log of the turn: template inspected, site written, Kazakh fallback filled, 14/14 automated tests PASS, screenshots taken and reviewed, documentation written.]

## Output used
Whole site structure, kk/ru/en texts, green/brown theme, mobile menu, Playwright test script, requirements and tests CSV, diagrams, README/AGENTS/LICENSES drafts.

## Problems found
- Claude removed its own SVG favicon because it contained an `http://` namespace URL (defect D-01).
- Faculty name "School of Information Systems and Engineering" and Kazakh/Russian spelling of the surname must be checked by me.
- Achievements were not provided, so the AI did not invent them (left as known limitation).
- I read all three languages; the Kazakh and Russian spelling of my surname is correct.

## Changes made
No manual edits to the generated code; the faculty name was fixed later in exchange-04 after I confirmed the correct name.

## Verification sources
Automated run of tests/check_site.py — 14/14 PASS (docs/evidence/automated_results.json); screenshots in docs/evidence/; my own reading of all three languages.
