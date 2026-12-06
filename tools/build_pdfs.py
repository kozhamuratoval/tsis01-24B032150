"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.
Usage: python3 tools/build_pdfs.py      (needs: pip install markdown playwright; playwright install chromium)
The PDFs are generated from docs/*.md, docs/*.csv and ai/*.md, so they always say the same thing."""
import base64, csv, html, json, pathlib, re
import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS, AI, OUT = ROOT / "docs", ROOT / "ai", ROOT / "submission"
SUB = json.loads((ROOT / "submission.json").read_text(encoding="utf-8"))

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #2b2620; }
h1 { color: #22362a; font-size: 20pt; border-bottom: 3px solid #7a5638; padding-bottom: 4px; page-break-before: always; }
h1.first { page-break-before: avoid; }
h2 { color: #345a3c; font-size: 13.5pt; margin-top: 18px; }
h3 { color: #4a3324; font-size: 11.5pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 8.8pt; page-break-inside: auto; }
th, td { border: 1px solid #c8a47e; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #e3ecdf; }
tr { page-break-inside: avoid; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; background: #f3eee4; padding: 0 2px; }
pre { background: #f3eee4; padding: 8px; white-space: pre-wrap; word-break: break-word; font-size: 8.3pt; border-left: 3px solid #5b8a5f; }
pre code { background: none; }
img { max-width: 100%; border: 1px solid #ddd; margin: 6px 0; }
img.small { max-width: 48%; }
.cover { text-align: center; padding-top: 70mm; }
.cover h1 { border: 0; font-size: 26pt; page-break-before: avoid; }
.cover p { font-size: 12pt; margin: 4px 0; }
.meta { color: #5e5449; font-size: 9pt; }
.figure-row { display: flex; gap: 8px; flex-wrap: wrap; }
.figure-row img { width: 31%; }
"""

def md(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

def md_file(path: pathlib.Path, shift=0) -> str:
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A# .*\n", "", text)  # drop the file title; the PDF has its own chapter heading
    if shift:
        text = re.sub(r"^(#+)", lambda m: "#" * min(6, len(m.group(1)) + shift), text, flags=re.M)
    return md(text)

def csv_table(path: pathlib.Path, cols=None) -> str:
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    cols = cols or list(rows[0].keys())
    head = "".join(f"<th>{html.escape(c)}</th>" for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(r.get(c, '') or '')}</td>" for c in cols) + "</tr>" for r in rows)
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"

def img(rel: str, cls="") -> str:
    p = (ROOT / rel).resolve()
    if not p.exists():
        return ""
    data = base64.b64encode(p.read_bytes()).decode()
    return f'<img class="{cls}" src="data:image/png;base64,{data}" alt="{html.escape(rel)}">'

def cover(title: str) -> str:
    return f"""<div class="cover"><h1 class="first">{title}</h1>
<p><b>{SUB['full_name']}</b> · {SUB['student_id']}</p>
<p>KBTU · Software Engineering · TSIS #01 · group {SUB['group']}</p>
<p>Website: {SUB['site_url']}</p><p>Repository: {SUB['repo_url']} (tag {SUB['release_tag']})</p>
<p>Vibe-coding platform: {SUB['vibe_platform']}</p><p class="meta">Generated from the repository sources by tools/build_pdfs.py</p></div>"""

def render(body: str, out: pathlib.Path, page) -> None:
    page.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", wait_until="load")
    page.pdf(path=str(out), format="A4", print_background=True,
             display_header_footer=True, header_template="<span></span>",
             footer_template="<div style='font-size:8px;width:100%;text-align:center;color:#777'>TSIS #01 · 24B032150 · <span class='pageNumber'></span>/<span class='totalPages'></span></div>",
             margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})

def report() -> str:
    parts = [cover("TSIS #01 Report — Vibe-coded personal website")]
    parts.append("<h1>1. Requirements baseline and Agile plan</h1>" + md_file(DOCS / "01_requirements.md", 1))
    parts.append("<h2>Requirements, user stories and acceptance criteria (requirements.csv)</h2>" + csv_table(DOCS / "requirements.csv"))
    parts.append("<h1>2. Content, privacy and ethics</h1>" + md_file(DOCS / "02_content_privacy.md", 1))
    d = DOCS / "diagrams"
    parts.append("<h1>3. Software design and UML</h1>" + md_file(DOCS / "03_design.md", 1)
                 + "<h2>Sitemap</h2>" + img("docs/diagrams/sitemap.png")
                 + "<h2>Use-case diagram</h2>" + img("docs/diagrams/use_case.png")
                 + "<h2>Sequence diagram: language switch</h2>" + img("docs/diagrams/sequence_language.png")
                 + "<h2>Component diagram</h2>" + img("docs/diagrams/components.png")
                 + "<h2>Wireframes</h2>" + md_file(d / "wireframes.md", 2))
    parts.append("<h1>4. Implementation</h1>" + md(
        "Generated with Claude (claude.ai, Claude Opus 5.5) from the requirements and design, then reviewed, corrected and refactored. "
        "Exact initial prompt: `docs/evidence/initial_prompt.md`; first usable output: `docs/evidence/first_output/`. "
        "Source: `src/index.html` (structure and markers), `src/css/style.css` (theme, responsive layout), "
        "`src/js/i18n.js` (all texts in kk / ru / en), `src/js/main.js` (language switching, mobile menu). "
        "Repository instructions: README.md and AGENTS.md (scope, commands, conventions, acceptance criteria).")
        + "<h2>Deployed site (desktop)</h2><div class='figure-row'>" + img("docs/evidence/deployed_kk.png") + img("docs/evidence/deployed_ru.png") + img("docs/evidence/deployed_en.png") + "</div>"
        + "<h2>Deployed site (mobile)</h2><div class='figure-row'>" + img("docs/evidence/deployed_mobile_en.png") + img("docs/evidence/deployed_mobile_ru.png") + "</div>")
    parts.append("<h1>5. Testing, security and quality</h1>" + md_file(DOCS / "04_testing.md", 1)
                 + "<h2>Executed tests (tests.csv)</h2>" + csv_table(DOCS / "tests.csv", ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "fix"]))
    parts.append("<h1>6. AI workflow and agentic review</h1>" + md_file(DOCS / "05_ai_review.md", 1)
                 + md("Full prompts and responses of the six exchanges: `submission/03_AI_Evidence.pdf` and `ai/exchange-01.md … exchange-06.md`."))
    parts.append("<h1>7. Deployment and launch</h1>" + md_file(DOCS / "06_deployment.md", 1))
    parts.append("<h1>8. Supervision checkpoints</h1>" + md_file(DOCS / "08_checkpoints.md", 1))
    parts.append("<h1>9. Reflection</h1>" + md_file(DOCS / "07_reflection.md", 1))
    return "\n".join(parts)

def ai_evidence() -> str:
    parts = [cover("TSIS #01 AI Evidence — six AI exchanges")]
    parts.append("<h1>Overview</h1>" + md(
        f"Tool: **Claude (claude.ai)**, model **Claude Opus 5.5**. Shared chat with all exchanges: {SUB['vibe_project_url']}\n\n"
        "| # | Stage | Date | Topic |\n|---|---|---|---|\n"
        + "\n".join(
            f"| {i} | {re.search(r'stage: *(.*)', (AI / f'exchange-0{i}.md').read_text(encoding='utf-8')).group(1)} | "
            f"{re.search(r'date: *(.*)', (AI / f'exchange-0{i}.md').read_text(encoding='utf-8')).group(1)} | "
            f"{re.search(r'## Prompt summary\n(.*)', (AI / f'exchange-0{i}.md').read_text(encoding='utf-8')).group(1)[:110]} |"
            for i in range(1, 7))))
    for f in sorted(AI.glob("exchange-*.md")):
        text = f.read_text(encoding="utf-8")
        meta = dict(re.findall(r"^(\w+): *(.*)$", text.split("---")[1], re.M))
        body = text.split("---", 2)[2]
        parts.append(f"<h1>Exchange {meta['id']} — {meta['stage']}</h1><p class='meta'>Date {meta['date']} · Tool {meta['tool']} · Model {meta['model']} · file {f.relative_to(ROOT)}</p>" + md(body))
    parts.append("<h1>Agentic review decisions</h1>" + md_file(DOCS / "05_ai_review.md", 1))
    return "\n".join(parts)

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(); page = b.new_page()
        render(report(), OUT / "01_Report.pdf", page)
        render(ai_evidence(), OUT / "03_AI_Evidence.pdf", page)
        b.close()
    print("built", OUT / "01_Report.pdf", OUT / "03_AI_Evidence.pdf")
