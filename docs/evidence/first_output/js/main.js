/* Language switching and mobile menu. No external libraries. */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "kk";
  var STORAGE_KEY = "site-lang";

  function readSaved() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null; // storage blocked (private mode): fall back to default
    }
  }

  function save(lang) {
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* ignore: language still switches, it is just not remembered */
    }
  }

  function pickInitialLang() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readSaved();
    if (SUPPORTED.indexOf(saved) !== -1) return saved;
    return DEFAULT_LANG;
  }

  function applyLang(lang) {
    var dict = window.I18N && window.I18N[lang];
    if (!dict) return;

    document.documentElement.lang = lang;
    document.title = dict.page_title;
    var meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute("content", dict.page_description);

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var key = nodes[i].getAttribute("data-i18n");
      if (Object.prototype.hasOwnProperty.call(dict, key)) {
        nodes[i].textContent = dict[key];
      }
    }

    var buttons = document.querySelectorAll(".lang-btn");
    for (var j = 0; j < buttons.length; j++) {
      var active = buttons[j].getAttribute("data-lang") === lang;
      buttons[j].setAttribute("aria-pressed", active ? "true" : "false");
    }
    save(lang);
  }

  function setupLangButtons() {
    var buttons = document.querySelectorAll(".lang-btn");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function (event) {
        applyLang(event.currentTarget.getAttribute("data-lang"));
      });
    }
  }

  function setupMenu() {
    var button = document.querySelector('[data-testid="menu"]');
    var nav = document.getElementById("site-nav");
    if (!button || !nav) return;

    function close() {
      nav.classList.remove("open");
      button.setAttribute("aria-expanded", "false");
    }

    button.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      button.setAttribute("aria-expanded", open ? "true" : "false");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.tagName === "A") close();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") close();
    });
  }

  setupLangButtons();
  setupMenu();
  applyLang(pickInitialLang());
})();
