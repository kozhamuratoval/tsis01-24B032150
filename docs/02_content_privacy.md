# Content, privacy and ethics

## Content inventory (kk, ru, en)
All texts live in `src/js/i18n.js` (58 keys, identical in kk, ru, en — test T-14).

| Section | Content | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- |
| intro | Name, KBTU Information Systems 3rd year, iOS developer, languages | ✓ | ✓ | ✓ | Liana (self) |
| education | KBTU (Almaty), School of Information Technology and Engineering (SITE), major, Abay School (Kyzylorda) | ✓ | ✓ | ✓ | Liana |
| subjects | Discrete Mathematics, Programming 1–2, Calculus 1–2, OOP, Web Development + short descriptions | ✓ | ✓ | ✓ | Subject list: Liana; descriptions: general course topics, drafted with AI, checked by Liana |
| activities | Yoga, swimming, video games, walks; nFactorial Incubator | ✓ | ✓ | ✓ | Liana |
| projects | Web Analyzer (nFactorial Incubator), iOS developer at Selana.nl, skills Swift / TypeScript / Python | ✓ | ✓ | ✓ | Liana |
| plans | Continue working as an iOS developer | ✓ | ✓ | ✓ | Liana |
| contact | LinkedIn profile link | ✓ | ✓ | ✓ | Liana's own public profile |
| privacy | Privacy statement | ✓ | ✓ | ✓ | Written for this site |

Images: no photographs, certificates or external icons are used. The "LK" avatar and leaves are pure CSS.

## Public / private / omitted
| Detail | Classification | Reason |
| --- | --- | --- |
| Full name | Public | Needed for a personal site |
| University, major, year | Public | Required content |
| High school name and city | Public | Required content; no address |
| Subjects | Public | Required content |
| Grades / GPA | Omitted | Forbidden by assignment |
| Student ID | Omitted on the site | Private identifier (used only in repo name as the course requires) |
| Phone number, home address, e-mail | Omitted | Private; LinkedIn used instead |
| Documents, certificates | Omitted | Forbidden by assignment |
| Personal photos | Omitted | Not needed; no private area |
| Employer (Selana.nl) and project names | Public | Professional experience, no confidential details |
| Achievements | Omitted for now | Not confirmed yet; not invented |

## Permissions
No other people are named or shown. Selana.nl is mentioned only as an employer name without logo or confidential information. No third-party photos are used.

## Risk assessment: oversharing, copyright, false claims, bias, account security
- **Oversharing:** only professional and study information; no phone, address, grades, documents. Automated test T-08 checks that no phone number appears.
- **Copyright:** all code and texts written for this project; no reused images, fonts or libraries (system fonts). See LICENSES.md.
- **False claims:** AI was told to use only facts provided by Liana; unclear details (achievements, Web Analyzer features) were left out instead of invented. Subject descriptions are generic and were checked against the course content by Liana.
- **Bias in generated text:** AI-generated wording was reviewed for exaggeration ("expert", "passionate" etc. avoided) and for correct Kazakh/Russian grammar; translations are reviewed by Liana.
- **Account security:** GitHub and InfinityFree accounts use strong unique passwords (and 2FA on GitHub where possible); no credentials in the repository (test T-13).

## Contact method
LinkedIn profile link (HTTPS). No form, no e-mail, no phone on the page.
