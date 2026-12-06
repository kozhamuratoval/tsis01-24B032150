# Design

## Sitemap and wireframes
- Sitemap: [diagrams/sitemap.mmd](diagrams/sitemap.mmd) — one page, eight anchored sections.
- Wireframes (desktop and mobile): [diagrams/wireframes.md](diagrams/wireframes.md).

## UML diagrams
- Use-case diagram: [diagrams/use_case.mmd](diagrams/use_case.mmd)
- Sequence diagram (language switch): [diagrams/sequence_language.mmd](diagrams/sequence_language.mmd)
- Component diagram: [diagrams/components.mmd](diagrams/components.mmd)

All diagrams are Mermaid source; they render on GitHub and at mermaid.live.

## Architecture and page structure
Static client-side site, no server code:

```
src/
  index.html      structure: header (brand, language buttons, menu), main (8 sections), footer
  css/style.css   theme (green #345a3c / brown #7a5638 / cream #f7f2e8), mobile-first layout
  js/i18n.js      content: window.I18N = { kk: {...}, ru: {...}, en: {...} }
  js/main.js      language switcher, persistence, mobile menu
```
Each text element has `data-i18n="key"`; each section has `data-section="name"`. The static HTML already contains the Kazakh text, so the page is readable even if JavaScript fails.

## Navigation
Sticky header with brand, language buttons and navigation links to `#education`, `#subjects`, `#activities`, `#projects`, `#plans`, `#contact`. Below 960 px the links are hidden behind the menu button (`data-testid="menu"`, `aria-expanded`); the menu closes after a link is chosen or Escape is pressed. A skip link leads to `<main>`.

## Language switching
Buttons `lang-kk`, `lang-ru`, `lang-en` call `applyLang(lang)`, which sets `<html lang>`, `<title>`, meta description, replaces the text of every `[data-i18n]` element, translates ARIA labels marked with `data-i18n-aria` (navigation, brand, LinkedIn link) and sets `aria-pressed`. Initial language: `?lang=` URL parameter → saved choice → default `kk`. See the sequence diagram.

## Storage
Only `localStorage["site-lang"]`, wrapped in try/catch (works in private mode, then the choice is simply not remembered). No cookies, no database, no server storage.

## Design decisions and trade-offs
1. **One page with client-side JS translations instead of three separate HTML files per language.**
   - Pro: one structure, one place for content, impossible for translations to get different layouts; language switches instantly without reload.
   - Con: search engines see only the default (Kazakh) text; without JS only Kazakh is shown. Accepted: the site is a personal portfolio, SEO is not a goal.
2. **Vanilla HTML/CSS/JS instead of a CSS framework (Bootstrap/Tailwind).**
   - Pro: no dependencies or licenses to manage, small size, every line is explainable, no external CDN (HTTPS/availability risk).
   - Con: responsive layout and components had to be written by hand; less ready-made UI.
3. **LinkedIn link instead of a contact form.**
   - Pro: no backend, no spam, no input-validation or data-storage risk, no personal e-mail exposed.
   - Con: visitors without LinkedIn cannot write directly.

## Reused components
None. No external libraries, fonts, icons or images. Testing uses Playwright (Apache-2.0) only as a development tool, not shipped to the site. See [../LICENSES.md](../LICENSES.md).
