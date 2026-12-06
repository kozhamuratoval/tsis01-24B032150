---
id: 1
date: 2026-12-05
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary
Uploaded the assignment PDF, the submission guide PDF and the repository template; asked what has to be done.

## Exact prompt
```
[attached: tsis01-template_1.zip, TSIS_01_Submission_Guide_1.pdf, Lesson_14_-_Software_Engineering_-_TSIS_01.pdf]
You must complete the form provided via the MS Forms link. This is MANDATORY.
Failure to do so will result in a score of 0.
All assignments are graded exclusively based on this form.
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.
Read the instructions in the file "TSIS #01 Submission Guide.pdf 1" carefully.

что надо делать
```

## Complete response
Коротко: нужно сделать **личный сайт с помощью ИИ (vibe coding)** на трёх языках (казахский, русский, английский), выложить его на бесплатный хостинг InfinityFree, оформить вокруг него инженерную документацию в GitHub-репозитории и **заполнить MS Forms**. Оценивают только форму. **Дедлайн: завтра, 6 декабря 2026, 23:59 (UTC+5)**, так что времени мало.

## 1. Сайт (Задачи 4–5)
Сделай его в бесплатном vibe-coding сервисе, например Bolt.new (платную подписку не покупать). На сайте должны быть:
- **Главная**: короткое представление о себе и переключатель языка.
- **Образование**: KBTU, твоя специальность, школа, которую ты окончила.
- **Пройденные предметы** с описаниями.
- **Хобби, достижения, внеучебная деятельность.**
- **Проекты и навыки.**
- **Планы на будущее.**
- **Контакты и короткое заявление о приватности.**

Нельзя публиковать телефон, домашний адрес, оценки, документы и личные фото.

**Технические требования (сайт проверяет скрипт):**
- Кнопки языка на каждой главной странице: `data-testid="lang-kk"`, `"lang-ru"`, `"lang-en"`. Если они в мобильном меню, у кнопки меню должно быть `data-testid="menu"`.
- При смене языка меняется `<html lang="kk|ru|en">`.
- Блоки помечены так: `data-section="intro"`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- На страницах есть `<meta charset="utf-8">`, viewport и осмысленный `<title>`.
- У всех картинок есть `alt`, на экране шириной 375 px нет горизонтальной прокрутки.
- Всё работает по HTTPS, нет битых ссылок и `http://`-ресурсов.

## 2. Хостинг (Задача 8)
Зарегистрируйся на InfinityFree и создай бесплатный поддомен, например `24B032150.freedev.app`. Покупать ничего не нужно. Загрузи файлы в `htdocs` и проверь сайт по HTTPS на всех трёх языках, на компьютере и на телефоне.

## 3. GitHub-репозиторий
Создай **публичный** репозиторий `tsis01-24B032150` из шаблона в zip-архиве. Основное, что нужно заполнить:

| Файл | Содержание |
|---|---|
| `src/` | файлы сайта |
| `docs/01_requirements.md` + `requirements.csv` | ≥8 функциональных требований (FR), ≥6 нефункциональных (NFR), ≥6 пользовательских историй (US) с критериями приёмки (AC) в формате Given/When/Then, бэклог, ≥2 итерации |
| `docs/02_content_privacy.md` | какие данные публичные, какие приватные, какие опущены; источники фото; риски |
| `docs/03_design.md` + `diagrams/` | архитектура, ≥2 проектных решения с компромиссами, диаграммы Mermaid/PlantUML (use-case или sequence, а также component или class), карта сайта, вайрфреймы для десктопа и мобильного |
| `docs/04_testing.md` + `tests.csv` | ≥12 тестов, каждый AC покрыт тестом; ручное тестирование хотя бы с одним другим человеком |
| `ai/exchange-01…06.md` | ≥6 **реальных** диалогов с ИИ: планирование, реализация, тестирование, отладка, рефакторинг, ревью |
| `docs/05_ai_review.md` | таблица ревью кода от ИИ: ≥3 принятых, ≥1 исправленное, ≥1 отклонённое предложение |
| `docs/06_deployment.md` | URL, дата запуска, скриншоты |
| `docs/07_reflection.md` | рефлексия на 400–600 слов |
| `docs/08_checkpoints.md` | что изменилось после проверок преподавателя |
| `docs/evidence/` | точный первый промпт и первый рабочий результат, скриншоты |
| `README.md`, `AGENTS.md`, `LICENSES.md`, `submission.json` | описание проекта, правила для ИИ-агента, лицензии, данные о сдаче |

Коммить постепенно и с понятными сообщениями, а не одним коммитом в конце.

## 4. Папка `submission/` (5 файлов)
1. `01_Report.pdf`: отчёт, собранный из docs.
2. `02_Source.txt`: ссылки на репозиторий и проект в vibe-платформе.
3. `03_AI_Evidence.pdf`: промпты и ответы ИИ.
4. `04_Demo.txt`: URL сайта, коммит, ограничения.
5. `05_presentation.pptx`: история разработки, функции, трудности, итоги.

## 5. Финал
1. Создай тег: `git tag v1.0` и `git push origin v1.0`.
2. Получи SHA коммита: `git rev-parse v1.0` (40 символов).
3. **Заполни MS Forms** (ссылка в задании в Teams): ID, ФИО, группа (`Tue, 13 - 16`, `Tue, 16 - 19` или `Thu, 14 - 17`), URL сайта, URL репозитория, SHA, название vibe-платформы.

⚠️ Всё должно быть настоящим: тесты, диалоги с ИИ, проверки. Если чего-то не было, так и напиши. Сайт должен быть твоим собственным: за похожие сайты проваливают обоих авторов.

Могу помочь со следующим шагом: составить первый промпт для Bolt по твоим данным или заполнить шаблоны (требования, диаграммы, тесты, `AGENTS.md`). Для этого напиши свою специальность в KBTU, школу, интересы, достижения и предметы, которые хочешь показать.

## Output used
Task breakdown: website requirements and markers, InfinityFree hosting, repository structure, list of submission files, final steps (tag v1.0, SHA, MS Forms). Used as the plan / backlog for the project.

## Problems found
The plan suggested Bolt.new as an example; I asked a follow-up whether I can use Claude instead and how AI exchanges are submitted.

## Changes made
Decided to use Claude as the vibe-coding platform (follow-up question in the same chat); GitHub connector was not available, so files are uploaded manually.

## Verification sources
Compared the plan with the original PDFs: Submission Guide pages 1–4, Lesson 14 slides 17–35 and 43–53.
