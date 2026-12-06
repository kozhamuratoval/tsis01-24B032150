# Requirements baseline

Full list with IDs: [requirements.csv](requirements.csv) (11 FR, 7 NFR, 8 US, 8 AC, iterations 1 and 2).

## Target audience
- Teachers and classmates at KBTU (course assessment).
- Recruiters and companies looking for an iOS / junior developer.
- Visitors who read Kazakh, Russian or English.

## User goals
- Quickly understand who Liana is: KBTU Information Systems student (3rd year) and iOS developer.
- See education, completed subjects, projects, experience and skills.
- Contact her through a professional channel (LinkedIn) without seeing private data.
- Read everything in their own language and on a phone.

## Scope
One-page static personal website with sections: intro, education, subjects, activities, projects, plans, contact, privacy. Three languages (kk, ru, en) switched on the client side. Hosted on InfinityFree over HTTPS.

## Constraints
- Free tools only: InfinityFree hosting and free subdomain, free AI assistant (Claude), public GitHub repository.
- Static hosting: HTML, CSS, vanilla JavaScript; no database, no build step.
- Required automated-check markers: `data-testid="lang-kk|lang-ru|lang-en|menu"`, `data-section="..."`, `<html lang>` change.
- Deadline: 6 December 2026, 23:59 (UTC+5).

## Risks
| Risk | Impact | Mitigation |
| --- | --- | --- |
| Wrong or unnatural Kazakh translation | Content requirement fails | Liana reviews all KK text herself |
| AI invents achievements or project details | False claims | Only facts given by Liana are used; unknown details left out |
| Private data published | Privacy violation | Content classification in 02_content_privacy.md; automated phone check (T-08) |
| Hosting adds http:// or ads / SSL not active | HTTPS check fails | Test deployed URL; wait for SSL certificate on InfinityFree |
| Little time before deadline | Incomplete submission | Small scope, one page, automated tests |

## Exclusions
- No login / authentication (`has_auth: false`), no private area.
- No contact form, no backend, no analytics, no cookies.
- No photos of people (no permission issues); no grades or documents.
- Achievements section content is not published yet (details not provided).

## Backlog and iterations
| Priority | Item | Iteration |
| --- | --- | --- |
| 1 | FR-01, FR-02: language switch + html lang | 1 |
| 2 | FR-04 – FR-10: all content sections in kk/ru/en | 1 |
| 3 | NFR-01, NFR-03, NFR-06: responsive, privacy, separate content | 1 |
| 4 | FR-11: mobile toggle menu | 2 |
| 5 | FR-03: remember language (localStorage) | 2 |
| 6 | NFR-02, NFR-04, NFR-05, NFR-07: accessibility, security, performance, sticky header | 2 |
| 7 | Deployment to InfinityFree + tests on hosted site | 2 |

Iteration 1 = content and language switching. Iteration 2 = mobile menu, persistence, accessibility, security review, deployment. Changes after checkpoints: see [08_checkpoints.md](08_checkpoints.md).
