#!/usr/bin/env python3
"""The Book of Ecotopia: lore/book_of_ecotopia.txt -> print_lore_a4_booklet.html + .pdf (repo root).

A4 portrait, two-column scripture with verse numbers, engraved plates (images/bw/), ministry icons from
the passport. Black on white for the mono laser. Refuses to build if the text contains an em dash or en dash,
or stock machine phrasing (the book is "made by devoted human hands").

Run: python3 lore/make_book.py   (needs playwright)
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
SRC = os.path.join(HERE, "book_of_ecotopia.txt")
OUT = os.path.join(ROOT, "print_lore_a4_booklet.html")
sys.path.insert(0, os.path.join(ROOT, "passport_v2"))
import make_passport_options as M  # noqa: E402

BANNED = ["—", "–", "tapestry", "testament to", "delve", "not merely", "it's not just", "isn't just",
          "in today's", "navigate the", "vibrant", "a rich ", "seamless", "embark", "furthermore", "moreover",
          "it is important to note", "in conclusion", "realm of", "ever-evolving", "unleash", "elevate"]

LEXICON = [
    ("Being told where to go", "Placement", "Service"),
    ("Rationing", "An honest appetite", "Purity"),
    ("Curfew", "Scheduled rest", "Radiance"),
    ("Being told to breathe less", "Mindful breathing", "Breath"),
    ("Water metering", "Flow balance", "Flow"),
    ("Confiscation", "Lightening", "Light"),
    ("Unpaid work", "The hive", "Industry"),
    ("Deleting your records", "Release back to nature", "Humus"),
    ("Reporting your neighbour", "Sharing a concern", "Vigilance"),
    ("Compulsory smiling", "Joy", "Joy"),
    ("Surveillance", "Attention", "Vigilance"),
    ("Interrogation", "A conversation", "Vigilance"),
    ("Punishment", "Correction", "all"),
    ("Debt", "Your share", "all"),
    ("Doubt", "Nostalgia", "all"),
    ("Leaving", "Stepping out, with permission", "all"),
]

esc = html.escape
CSS = """
@import url('https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&family=Cinzel:wght@400;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:16mm 15mm 17mm 15mm}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'EB Garamond',Georgia,serif;color:#000;background:#fff;font-size:10.6pt;line-height:1.36}
.cover{height:262mm;break-after:page;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.title{height:262mm;break-before:page;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;break-after:page}
.cover .over,.title .num{font:400 8pt 'Cinzel',serif;letter-spacing:.5em;text-transform:uppercase;margin-bottom:5mm}
.cover h1{font:400 48pt 'UnifrakturMaguntia',serif;line-height:1.02}
.cover .sub{font:400 10pt 'Cinzel',serif;letter-spacing:.25em;text-transform:uppercase;margin:4mm 0 8mm}
.cover img{width:62mm;height:62mm;margin:2mm 0 8mm}
.cover .decree,.title .inv{font-style:italic;font-size:12.5pt;max-width:120mm;line-height:1.55;border-top:1px solid #000;border-bottom:1px solid #000;padding:4mm 6mm}
.onecopy{margin-top:10mm;font:400 11pt 'Cinzel',serif;letter-spacing:.4em;text-transform:uppercase;border:1.4px solid #000;outline:.5px solid #000;outline-offset:-1.6mm;padding:4mm 8mm}
.onecopy span{display:block;font:italic 400 10.5pt 'EB Garamond',serif;letter-spacing:0;text-transform:none;margin-top:2mm;line-height:1.5}
.fields{margin-top:10mm;width:95mm;text-align:left;font:400 8pt 'Cinzel',serif;letter-spacing:.12em;text-transform:uppercase}
.fields div{border-bottom:1px solid #000;padding:3.2mm 0 1mm}
.cover .pub{margin-top:9mm;font:400 7pt 'Cinzel',serif;letter-spacing:.3em;text-transform:uppercase;line-height:2}
.title h1{font:400 40pt 'UnifrakturMaguntia',serif;line-height:1.05;margin-bottom:3mm}
.title .tsub{font:400 10pt 'Cinzel',serif;letter-spacing:.22em;text-transform:uppercase;margin-bottom:9mm}
.title .orn{font-size:16pt;letter-spacing:.6em;margin:8mm 0}
.chapter{columns:2;column-gap:8mm;column-rule:.5px solid #000;margin-bottom:5mm}
.chead{column-span:all;text-align:center;margin:1mm 0 4mm;break-after:avoid}
.chead h2{font:400 23pt 'UnifrakturMaguntia',serif;line-height:1.05}
.chead .cs{font:400 7.6pt 'Cinzel',serif;letter-spacing:.3em;text-transform:uppercase;margin-top:1.2mm}
.chead .rule{margin:2.2mm auto 0;width:40mm;border-top:1px solid #000;border-bottom:1px solid #000;height:2px}
p.v{text-align:justify;hyphens:auto;margin-bottom:1.6mm}
p.v sup{font:700 6.4pt 'Cinzel',serif;margin-right:1.2mm;vertical-align:.35em}
p.v .dc{font:400 33pt 'UnifrakturMaguntia',serif;float:left;line-height:.8;margin:1.2mm 1.6mm 0 0}
figure{text-align:center;break-inside:avoid}
figure img{max-width:100%;border:1px solid #000;padding:1.2mm;background:#fff}
figure.plate{column-span:all;margin:1mm 0 5mm}
figure.plate img{max-height:118mm}
figure.float{margin:1mm 0 3mm}
figure.float img{max-height:62mm}
figcaption{font:400 6.8pt 'Cinzel',serif;letter-spacing:.14em;text-transform:uppercase;font-style:italic;margin-top:1.3mm}
.box{border:1px solid #000;border-left:3.5px solid #000;padding:3.4mm 3.6mm 2.6mm;margin:3.5mm 0 3.5mm;position:relative;break-inside:avoid;font-style:italic;line-height:1.5}
.box .bl{position:absolute;top:-2.4mm;left:3mm;background:#fff;padding:0 1.4mm;font:400 6.6pt 'Cinzel',serif;letter-spacing:.24em;text-transform:uppercase;font-style:normal}
.quote{text-align:center;font-style:italic;font-size:12pt;margin:3mm 0 4mm;break-inside:avoid}
.quote:before,.quote:after{content:"\\2726";display:block;font-style:normal;font-size:8pt;margin:1mm 0}
.orn{text-align:center;letter-spacing:.6em;margin:3mm 0}
.mb{border:1px solid #000;outline:.5px solid #000;outline-offset:-1.6mm;padding:3.4mm 3.8mm;margin:0 0 4mm;break-inside:avoid;display:flex;gap:3.4mm}
.mb svg{width:15mm;height:15mm;flex:none}
.mb .mn{font:400 19pt 'UnifrakturMaguntia',serif;line-height:1}
.mb .mp{font:400 6.4pt 'Cinzel',serif;letter-spacing:.2em;text-transform:uppercase;margin:.8mm 0 1.6mm}
.mb .mt{text-align:justify;hyphens:auto;line-height:1.38}
.mb .ms{font-style:italic;text-align:center;border-top:.6px solid #000;margin-top:1.8mm;padding-top:1.2mm}
table.lex{column-span:all;width:100%;border-collapse:collapse;margin:2mm 0 5mm;font-size:10pt}
table.lex th{font:400 7pt 'Cinzel',serif;letter-spacing:.18em;text-transform:uppercase;border-bottom:1.6px solid #000;text-align:left;padding:1.4mm}
table.lex td{border-bottom:.5px solid #000;padding:1.4mm}
table.lex td:first-child{text-decoration:line-through}
table.lex td:nth-child(2){font-weight:600}
.pb{break-after:page}
@media screen{body{background:#555;padding:10mm 0}.sheet{background:#fff;width:210mm;margin:0 auto;padding:16mm 15mm}.frame,.runner{display:none}}
"""


def check(text):
    low = text.lower()
    bad = [b for b in BANNED if b in low]
    if bad:
        lines = [f"  line {i + 1}: {ln.strip()[:90]}" for i, ln in enumerate(text.splitlines())
                 for b in bad if b in ln.lower()]
        raise SystemExit("book_of_ecotopia.txt contains banned text " + repr(bad) + ":\n" + "\n".join(lines[:20]))


def img(f):
    p = os.path.join(ROOT, "images", "bw", f)
    if not os.path.exists(p):
        raise SystemExit(f"missing image images/bw/{f}")
    return "images/bw/" + f


def inline(s):
    s = esc(s).replace("&lt;br&gt;", "<br>")
    return s


def build():
    raw = open(SRC).read()
    body_lines = [ln for ln in raw.splitlines() if not ln.startswith("#") or ln.startswith("## ")]
    check("\n".join(body_lines))
    out, chapter_open, vn = [], False, 0

    def close():
        nonlocal chapter_open
        if chapter_open:
            out.append("</div>")
            chapter_open = False

    seal = os.path.relpath(os.path.join(ROOT, "passport_v2", "great_seal_bw.svg"), ROOT)
    out.append(f"""<div class="cover"><div class="over">By decree of R.E.I.G.N.</div>
<h1>The Book of<br>Ecotopia</h1><div class="sub">The Sacred Chronicle of R.E.I.G.N.</div>
<img src="{seal}" alt="">
<div class="decree">The world was given whole, and nobody kept the receipt.<br>Now every breath is counted, and every citizen is free.</div>
<div class="onecopy">The one copy<span>Kept by the Wardens of R.E.I.G.N.<br>Read it here. It may not be carried away.<br>There is no other.</span></div>
<div class="pub">Year Zero of the Ledger<br>Made by devoted human hands</div></div>""")
    for ln in body_lines:
        ln = ln.strip()
        if not ln:
            continue
        if ln.startswith("=== "):
            close()
            parts = [p.strip() for p in ln[4:].split("|")]
            kind, num, title, sub, inv = (parts + [""] * 5)[:5]
            if kind == "FOREWORD":
                continue
            out.append(f'<div class="title"><div class="num">{esc(num)}</div><h1>{esc(title)}</h1>'
                       f'<div class="tsub">{esc(sub)}</div><div class="orn">&#10022; &#10022; &#10022;</div>'
                       f'<div class="inv">{esc(inv)}</div></div>')
        elif ln.startswith("## "):
            close()
            t, _, s = ln[3:].partition("|")
            out.append(f'<div class="chapter"><div class="chead"><h2>{esc(t.strip())}</h2>'
                       f'<div class="cs">{esc(s.strip())}</div><div class="rule"></div></div>')
            chapter_open, vn = True, 0
        elif ln.startswith("[plate:") or ln.startswith("[float:"):
            kind = "plate" if ln.startswith("[plate:") else "float"
            f, _, cap = ln[ln.index(":") + 1:-1].partition("|")
            out.append(f'<figure class="{kind}"><img src="{img(f.strip())}" alt=""><figcaption>{esc(cap.strip())}</figcaption></figure>')
        elif ln.startswith("[box:"):
            label, _, txt = ln[5:].partition("]")
            out.append(f'<div class="box"><span class="bl">{esc(label.strip())}</span>{inline(txt.strip())}</div>')
        elif ln.startswith("[quote]"):
            out.append(f'<div class="quote">{esc(ln[7:].strip())}</div>')
        elif ln == "[orn]":
            out.append('<div class="orn">&#10022; &#10022; &#10022;</div>')
        elif ln == "[page]":
            out.append('<div class="pb"></div>')
        elif ln == "[lexicon]":
            rows = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in LEXICON)
            out.append(f'<table class="lex"><tr><th>The old word (noted)</th><th>The approved word</th><th>Ministry</th></tr>{rows}</table>')
        elif ln.startswith("[ministry:"):
            name, key, plague, text, saying = [p.strip() for p in ln[10:-1].split("|")]
            out.append(f'<div class="mb"><svg viewBox="60 64 80 80">{M.ICONS[key]}</svg><div>'
                       f'<div class="mn">{esc(name)}</div><div class="mp">Ministry of {esc(name)} &middot; {esc(plague)}</div>'
                       f'<div class="mt">{esc(text)}</div><div class="ms">{esc(saying)}</div></div></div>')
        elif ln.startswith("["):
            raise SystemExit("unknown markup: " + ln[:60])
        else:
            vn += 1
            if vn == 1:
                out.append(f'<p class="v"><span class="dc">{esc(ln[0])}</span>{esc(ln[1:])}</p>')
            else:
                out.append(f'<p class="v"><sup>{vn}</sup>{esc(ln)}</p>')
    close()
    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Book of Ecotopia</title>'
           f'<style>{CSS}</style></head><body>'
           f'<div class="sheet">{"".join(out)}</div></body></html>')
    open(OUT, "w").write(doc)
    words = len(re.sub(r"<[^>]+>", " ", "".join(out)).split())
    return OUT, words


def render(p):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        pg.set_default_timeout(300_000)
        pg.goto("file://" + os.path.abspath(p), wait_until="networkidle")
        pg.evaluate("document.fonts.ready.then(() => true)")
        pg.emulate_media(media="print")
        foot = ('<div style="width:100%;text-align:center;font-family:Georgia,serif;font-size:7px;letter-spacing:3px">'
                'THE BOOK OF ECOTOPIA &middot; <span class="pageNumber"></span> &middot; BY DECREE OF R.E.I.G.N.</div>')
        pg.pdf(path=p[:-5] + ".pdf", prefer_css_page_size=True, print_background=True, display_header_footer=True,
               header_template='<div></div>', footer_template=foot)
        b.close()


if __name__ == "__main__":
    p, words = build()
    render(p)
    print(f"{words} words -> {p[:-5]}.pdf")
