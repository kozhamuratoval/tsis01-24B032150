---
id: 4
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary
Confirmed that the faculty name on the site was wrong and gave the correct one.

## Exact prompt
```
yes , School of Information Technology and Engineering (SITE)
```
(answer to Claude's question whether "School of Information Systems and Engineering" is the correct faculty name)

## Complete response
**Reply 1:**

Исправил название факультета во всех трёх языках:
- **KK:** Ақпараттық технологиялар және инженерия мектебі (SITE)
- **RU:** Школа информационных технологий и инженерии (SITE)
- **EN:** School of Information Technology and Engineering (SITE)

Тесты прошёл заново, все 14 PASS. Ошибка записана как дефект D-02 в `04_testing.md`, оформлен exchange-04 (debugging).

**Что сделать сейчас:** загрузи новый site.zip на хостинг (htdocs → Upload → Zip & Extract), открой сайт, обнови страницу (Cmd+Shift+R) и проверь раздел «Образование» на всех трёх языках.

**Follow-up prompt:** `ничего не изменилось` (screenshot: hosted site still shows the old faculty name)

**Reply 2:**

Причин может быть две: загрузился старый архив (браузер мог сохранить новый как `site (1).zip`, а выбран был старый `site.zip`) или браузер и хостинг показывают старую копию файла из кэша. Я исправил второе: добавил к ссылкам на CSS и JS версию `?v=2`, чтобы браузер всегда брал новые файлы. Тесты снова прошли, 14 из 14.

**Сделай так:** 1) в `htdocs` удали старые `index.html`, `css`, `js`; 2) загрузи **site-v2.zip**; 3) открой `htdocs/js/i18n.js` и найди слово **SITE** (три места); 4) открой сайт в приватном окне Safari.

Ещё: репозиторий называется `tsis1`, а должен называться точно **`tsis01-24B032150`** (Settings → General → Repository name); проверь замочек HTTPS, при необходимости выпусти сертификат в InfinityFree → SSL Certificates.

**Result:** `изменилось` — the hosted site shows the new name.

## Output used
Corrected texts:

- kk: Ақпараттық технологиялар және инженерия мектебі (SITE)
- ru: Школа информационных технологий и инженерии (SITE)
- en: School of Information Technology and Engineering (SITE)

## Problems found
The first version used the faculty name exactly as I typed it in the initial prompt ("School of Informational Systems and Engineering"), which was not the official name. The AI flagged it as uncertain but did not change it without confirmation.

## Changes made
Faculty name fixed in all languages; new site.zip uploaded to InfinityFree htdocs.

## Follow-up in the same exchange
Prompt: `ничего не изменилось` (with a screenshot of the hosted site still showing the old name). Claude explained the likely causes (old zip selected, or cached i18n.js), added cache-busting `?v=2` to the CSS/JS links, re-ran tests (14/14 PASS), built site-v2.zip and gave steps to verify the file on the server. Recorded as defect D-03.

## Verification sources
Official KBTU faculty name (SITE); automated tests 14/14 PASS; re-upload of site-v2.zip checked in Safari — the hosted site shows the new name.
