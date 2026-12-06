"""Automated checks for the TSIS #01 site (Playwright, Chromium).
Usage:  python3 tests/check_site.py http://localhost:8000/      (local)
        python3 tests/check_site.py https://<your-site>/        (deployed)
Prints one PASS/FAIL line per test id used in docs/tests.csv."""
import re, sys, json, pathlib
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000/"
ROOT = pathlib.Path(__file__).resolve().parents[1]
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
results = {}

def check(tid, ok, note=""):
    results[tid] = ("PASS" if ok else "FAIL", note)
    print(f"{tid}: {'PASS' if ok else 'FAIL'} {note}")

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---- desktop
    ctx = b.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)

    page.click('[data-testid="lang-ru"]')
    t = page.inner_text('[data-section="education"]')
    check("T-01", page.evaluate("document.documentElement.lang") == "ru" and "Образование" in t
          and "Кожамуратова" in page.title(), "html lang=ru, RU text + title")

    page.click('[data-testid="lang-kk"]')
    check("T-02", page.evaluate("document.documentElement.lang") == "kk" and "Білім" in page.inner_text('[data-section="education"]')
          and "Қожамұратова" in page.title(), "html lang=kk, KK text + title")

    page.click('[data-testid="lang-en"]')
    check("T-03", page.evaluate("document.documentElement.lang") == "en" and "Education" in page.inner_text('[data-section="education"]'),
          "html lang=en, EN text")

    page.reload()
    check("T-04", page.evaluate("document.documentElement.lang") == "en", "language kept after reload")

    proj = page.inner_text('[data-section="projects"]')
    check("T-05", all(s in proj for s in ["Web Analyzer", "Selana.nl", "Swift", "TypeScript", "Python"]), "projects + skills shown")

    edu = page.inner_text('[data-section="education"]')
    n_subj = page.locator('[data-section="subjects"] li').count()
    check("T-06", "KBTU" in edu and "Information Systems" in edu and "Abay" in edu and n_subj == 5, f"education ok, {n_subj} subjects")

    missing = [s for s in SECTIONS if page.locator(f'[data-section="{s}"]').count() == 0]
    ids = all(page.locator(f'[data-testid="lang-{l}"]').count() == 1 for l in ["kk", "ru", "en"])
    check("T-10", not missing and ids, f"missing sections: {missing}")

    head_ok = page.locator('meta[charset="utf-8"]').count() == 1 and page.locator('meta[name="viewport"]').count() == 1 and len(page.title()) > 5
    imgs_no_alt = page.evaluate("[...document.images].filter(i=>!i.hasAttribute('alt')).length")
    check("T-11", head_ok and imgs_no_alt == 0, f"meta ok={head_ok}, images without alt={imgs_no_alt}")

    hrefs = page.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'))")
    bad_anchor = [h for h in hrefs if h.startswith("#") and page.locator(h).count() == 0]
    insecure = [h for h in hrefs if h.startswith("http://")]
    src_insecure = page.evaluate("[...document.querySelectorAll('[src],link[href]')].map(e=>e.getAttribute('src')||e.getAttribute('href')).filter(u=>u.startsWith('http://'))")
    check("T-12", not bad_anchor and not insecure and not src_insecure and not errors,
          f"broken anchors={bad_anchor} insecure={insecure+src_insecure} js errors={errors}")

    contact = page.inner_text('[data-section="contact"]')
    link = page.get_attribute('[data-section="contact"] a', "href")
    no_phone = not re.search(r"\+?\d[\d\s\-()]{8,}", page.inner_text("body")) and page.locator('a[href^="tel:"]').count() == 0
    check("T-08", link.startswith("https://www.linkedin.com/") and no_phone, "LinkedIn over HTTPS, no phone")

    # keyboard: first Tab focuses skip link
    page.goto(URL)
    page.keyboard.press("Tab")
    focused = page.evaluate("document.activeElement.className")
    check("T-09", "skip-link" in focused, f"first focus = {focused}")
    ctx.close()

    # ---- mobile 375 px
    m = b.new_context(viewport={"width": 375, "height": 740}, is_mobile=True, has_touch=True)
    mp = m.new_page()
    mp.goto(URL)
    overflow = {}
    for lang in ["kk", "ru", "en"]:
        mp.click(f'[data-testid="lang-{lang}"]')
        overflow[lang] = mp.evaluate("document.documentElement.scrollWidth > window.innerWidth")
    nav_hidden = not mp.is_visible("#site-nav a")
    mp.click('[data-testid="menu"]')
    nav_shown = mp.is_visible('#site-nav a[href="#projects"]')
    mp.click('#site-nav a[href="#projects"]')
    closed = not mp.is_visible("#site-nav a")
    mp.screenshot(path=str(ROOT / "docs/evidence/t07_mobile_375.png"), full_page=False)
    check("T-07", not any(overflow.values()) and nav_hidden and nav_shown and closed,
          f"overflow={overflow} menu hidden->shown->closed={nav_hidden},{nav_shown},{closed}")
    m.close()
    b.close()

# ---- static: every key in all languages, no secrets
src = (ROOT / "src/js/i18n.js").read_text(encoding="utf-8")
blocks = re.split(r"\n  (kk|ru|en): \{", src)
keys = {blocks[i]: set(re.findall(r"^\s+(\w+):", blocks[i + 1], re.M)) for i in range(1, len(blocks), 2)}
check("T-14", keys["kk"] == keys["ru"] == keys["en"], f"{len(keys['kk'])} keys per language")

secret_pat = re.compile(r"(password|passwd|api[_-]?key|secret|token)\s*[:=]", re.I)
hits = [str(f.relative_to(ROOT)) for f in ROOT.rglob("*") if f.is_file() and f.suffix in {".html", ".js", ".css", ".json", ".md", ".txt"}
        and ".git" not in f.parts and f.name != "check_site.py" and secret_pat.search(f.read_text(encoding="utf-8", errors="ignore"))]
check("T-13", not hits, f"files with secret-like strings: {hits}")

json.dump(results, open(ROOT / "docs/evidence/automated_results.json", "w"), ensure_ascii=False, indent=1)
