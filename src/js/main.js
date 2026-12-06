/* Language switching and mobile menu. No external libraries.
   Content lives in js/i18n.js; this file only applies it. */
(() => {
  "use strict";

  const SUPPORTED = ["kk", "ru", "en"];
  const DEFAULT_LANG = "kk";
  const STORAGE_KEY = "site-lang";

  const root = document.documentElement;
  const langButtons = document.querySelectorAll(".lang-btn");
  const menuButton = document.querySelector('[data-testid="menu"]');
  const nav = document.getElementById("site-nav");

  /* ---------- storage (may be blocked, e.g. private mode) ---------- */
  const storage = {
    get() {
      try { return window.localStorage.getItem(STORAGE_KEY); } catch { return null; }
    },
    set(value) {
      try { window.localStorage.setItem(STORAGE_KEY, value); } catch { /* not remembered, still works */ }
    },
  };

  const isSupported = (lang) => SUPPORTED.includes(lang);

  function initialLang() {
    const fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (isSupported(fromUrl)) return fromUrl;
    const saved = storage.get();
    return isSupported(saved) ? saved : DEFAULT_LANG;
  }

  /* ---------- translation ---------- */
  function translate(selector, attribute, dict, apply) {
    document.querySelectorAll(selector).forEach((el) => {
      const key = el.getAttribute(attribute);
      if (Object.prototype.hasOwnProperty.call(dict, key)) apply(el, dict[key]);
    });
  }

  function applyLang(lang) {
    const dict = window.I18N?.[lang];
    if (!dict) return;

    root.lang = lang;
    document.title = dict.page_title;
    document.querySelector('meta[name="description"]')?.setAttribute("content", dict.page_description);

    // textContent only: content is never parsed as HTML
    translate("[data-i18n]", "data-i18n", dict, (el, text) => { el.textContent = text; });
    translate("[data-i18n-aria]", "data-i18n-aria", dict, (el, text) => el.setAttribute("aria-label", text));

    langButtons.forEach((btn) => btn.setAttribute("aria-pressed", String(btn.dataset.lang === lang)));
    storage.set(lang);
  }

  /* ---------- mobile menu ---------- */
  function setMenu(open) {
    if (!menuButton || !nav) return;
    nav.classList.toggle("open", open);
    menuButton.setAttribute("aria-expanded", String(open));
  }

  /* ---------- events ---------- */
  langButtons.forEach((btn) => btn.addEventListener("click", () => applyLang(btn.dataset.lang)));

  menuButton?.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
  nav?.addEventListener("click", (event) => {
    if (event.target.closest("a")) setMenu(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") setMenu(false);
  });

  applyLang(initialLang());
})();
