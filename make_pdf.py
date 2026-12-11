"""Render README.md to results/report.pdf (needs: pip install markdown playwright)."""
import os
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
CSS = """
@page { size: A4; margin: 16mm 15mm; }
body { font: 10.5pt/1.5 -apple-system, 'Segoe UI', Inter, Helvetica, Arial, sans-serif; color: #191919; }
h1 { font-size: 20pt; margin: 0 0 8pt; }
h1:not(:first-of-type) { font-size: 17pt; margin-top: 0; break-before: page; }
h2 { font-size: 14pt; margin: 18pt 0 6pt; border-bottom: 1px solid #e6e6e6; padding-bottom: 3pt; break-after: avoid; break-inside: avoid; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; break-after: avoid; }
p, li { orphans: 3; widows: 3; }
p:has(> strong:only-child) { break-after: avoid; margin-bottom: 2pt; }
img { max-width: 100%; display: block; margin: 8pt auto; break-inside: avoid; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 9.5pt; white-space: nowrap; break-inside: avoid; font-variant-numeric: tabular-nums; }
th, td { padding: 3pt 6pt; border-bottom: 1px solid #e6e6e6; }
th, td:first-child { white-space: normal; }
th { text-align: left; color: #666; font-weight: 600; border-bottom: 1px solid #999; }
pre { background: #f5f5f5; padding: 8pt; border-radius: 4px; font-size: 8.5pt; break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; font-size: 9.5pt; }
a { color: #257de0; text-decoration: none; }
"""
md = (ROOT / "README.md").read_text()
md = md.split("Run `python backtest.py`")[0] + md[md.index("## Summary"):]
body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])
html = f"<!doctype html><meta charset='utf-8'><style>{CSS}</style>{body}"
tmp = ROOT / "_report.html"
tmp.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/opt/pw-browsers/chromium'))
    pg = b.new_page()
    pg.goto(tmp.as_uri())
    pg.pdf(path=str(ROOT / "results" / "report.pdf"), format="A4", print_background=True,
           display_header_footer=True, header_template="<span></span>",
           footer_template="<div style='font-size:8px;color:#888;width:100%;text-align:center'>"
                           "S&amp;P 500 + CIEQPU in a Polish 1-3Y bond portfolio &middot; <span class='pageNumber'></span>/<span class='totalPages'></span></div>")
    b.close()
tmp.unlink()
