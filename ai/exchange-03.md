---
id: 3
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary
Sent the deployed URL and asked Claude to test the hosted site; then sent screenshots of the hosted site in EN, KK and RU.

## Exact prompt
```
https://24b032150.gt.tc
```
(follow-up message in the same exchange: three screenshots of the deployed site in EN, KK and RU)

## Complete response
**Reply 1 (after the URL):**

Проверить сайт отсюда не получилось: мой сервер не открывает внешние адреса, а InfinityFree к тому же блокирует ботов проверкой через JavaScript. Это ограничение моей среды, на твой сайт оно не влияет. Поэтому проверку на опубликованном сайте сделай сама, это займёт минут 10.

**Проверь на компьютере:** 1) замочек HTTPS; 2) KK → RU → EN меняют весь текст и название вкладки; 3) все ссылки меню ведут к своим разделам; 4) ссылка LinkedIn открывает профиль; 5) после обновления страницы язык сохраняется; 6) 3 скриншота.
**Проверь на телефоне:** 7) нет прокрутки вбок; 8) ☰ открывает и закрывает меню; 9) все три языка, 1–2 скриншота.
**Проверь с другим человеком** (обязательно).

По твоим результатам я добавлю тесты T-15…T-18 в `tests.csv` и заполню `06_deployment.md`.

[Tool log: `python3 tests/check_site.py https://24b032150.gt.tc/` → `net::ERR_TUNNEL_CONNECTION_FAILED`; web fetch of the site → refused.]

**Reply 2 (after three screenshots EN / KK / RU):**

Сайт открывается на хостинге, все три языка переключаются правильно. Я обновил архив: твои скриншоты сохранены как `deployed_en/kk/ru.png`; адрес `https://24b032150.gt.tc/` вписан в `submission.json`, `README.md`, `04_Demo.txt` и `06_deployment.md`; добавлен тест T-15 (PASS); оформлен exchange-03.

Осталось проверить: замочек HTTPS; ссылки меню и кнопка LinkedIn; телефон; проверка с человеком.

**Ещё одно, важно:** на сайте написано «School of Information Systems and Engineering». Это точно название твоего факультета? Если это **School of Information Technology and Engineering (SITE)**, напиши — я исправлю его во всех трёх языках.

## Output used
Manual test checklist; T-15 row in tests.csv; deployment notes.

## Problems found
The automated script cannot test the hosted site from Claude's environment; InfinityFree blocks bots with a JavaScript check. Hosted testing had to be done manually.

## Changes made
I checked HTTPS, menu links and the LinkedIn link on my laptop, the mobile layout on my iPhone, and my sister tested on an iPhone 15 Pro: everything worked, no remarks (T-16, T-17, T-18).

## Verification sources
My own browser on the deployed site (screenshots docs/evidence/deployed_*.png).
