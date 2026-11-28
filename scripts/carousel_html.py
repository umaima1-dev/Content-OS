#!/usr/bin/env python3
"""Render a carousel deck (JSON) to one HTML file of 1080x1350 slides. Standard library only.

Usage: carousel_html.py deck.json [--out carousel.html]
Open the HTML in a browser and screenshot each slide, or print to PDF at 1080x1350.
Slide types: hook, body, cta. Fields: heading, body, sub.
"""
import argparse, html, json, os, re, sys

HEX = re.compile(r"^#[0-9a-fA-F]{3,8}$")
FONT = re.compile(r"^[A-Za-z0-9 \-]{1,40}$")

def esc(s): return html.escape(str(s or ""), quote=True)

def theme_value(t, key, default, check):
    v = str(t.get(key, default))
    return v if check.match(v) else default

def render(deck):
    t = deck.get("theme", {})
    bg = theme_value(t, "background", "#111111", HEX)
    fg = theme_value(t, "text", "#F5F5F0", HEX)
    ac = theme_value(t, "accent", "#FF5A36", HEX)
    hf = theme_value(t, "heading_font", "Inter", FONT)
    bf = theme_value(t, "body_font", "Inter", FONT)
    slides = deck.get("slides", [])
    if not slides: raise ValueError("deck has no slides")
    fams = "&".join("family=" + f.replace(" ", "+") + ":wght@400;700;900" for f in sorted({hf, bf}))
    n = len(slides)
    out = [f"""<!doctype html><html><head><meta charset="utf-8"><title>{esc(t.get('brand', 'Carousel'))}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fams}&display=swap">
<style>
@page {{ size: 1080px 1350px; margin: 0 }}
*{{box-sizing:border-box;margin:0}}
body{{background:#444;font-family:'{bf}',sans-serif}}
.slide{{width:1080px;height:1350px;background:{bg};color:{fg};padding:90px;display:flex;flex-direction:column;justify-content:center;position:relative;margin:0 auto 24px;page-break-after:always;overflow:hidden}}
.slide h1,.slide h2{{font-family:'{hf}',sans-serif;line-height:1.08;font-weight:900}}
.hook h1{{font-size:96px}} .body h2{{font-size:72px;margin-bottom:44px}} .cta h2{{font-size:88px;margin-bottom:44px}}
.slide p{{font-size:48px;line-height:1.3}} .sub{{margin-top:44px;color:{ac};font-size:44px;font-weight:700}}
.bar{{width:120px;height:12px;background:{ac};margin-bottom:56px}}
.foot{{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;font-size:34px;opacity:.7}}
@media print{{body{{background:none}} .slide{{margin:0}}}}
</style></head><body>"""]
    for i, s in enumerate(slides, 1):
        ty = s.get("type", "body")
        if ty not in ("hook", "body", "cta"): ty = "body"
        tag = "h1" if ty == "hook" else "h2"
        inner = f'<div class="bar"></div><{tag}>{esc(s.get("heading"))}</{tag}>'
        if s.get("body"): inner += f'<p>{esc(s["body"])}</p>'
        if s.get("sub"): inner += f'<div class="sub">{esc(s["sub"])}</div>'
        out.append(f'<section class="slide {ty}">{inner}<div class="foot"><span>{esc(t.get("handle"))}</span><span>{i}/{n}</span></div></section>')
    out.append("</body></html>")
    return "\n".join(out)

def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("deck"); ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        deck = json.load(open(a.deck, encoding="utf-8"))
        page = render(deck)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr); return 2
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.deck)), "carousel.html")
    open(out, "w", encoding="utf-8").write(page)
    print("wrote", out); return 0

if __name__ == "__main__":
    sys.exit(main())
