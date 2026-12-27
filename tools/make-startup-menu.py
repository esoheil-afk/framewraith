#!/usr/bin/env python3
"""Draws the startup menu's pictures: background, logo with the name, line and corners.
They're apart, so none of them gets stretched on a screen with another shape.
Needs playwright. Run by hand after a change: python3 tools/make-startup-menu.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "system_files/usr/share/switchkit/startup-menu"
NAME = dict(line.split("=", 1) for line in (ROOT / "distro.env").read_text().splitlines() if "=" in line and not line.startswith("#"))["DISTRO_NAME"].strip('"')
PAGE = f"""<style>@font-face{{font-family:C;src:url(file://{ROOT}/site/fonts/chakra-petch-latin-700-normal.woff2)}}
*{{margin:0}}body{{width:1920px;height:1080px;overflow:hidden;position:relative}}
#bg{{position:absolute;inset:0;background:radial-gradient(1500px 620px at 50% 118%,rgba(47,227,155,.26),transparent 70%),radial-gradient(1100px 600px at 50% 18%,#141c2b,transparent 75%),#080a10}}
#logo{{position:absolute;top:172px;left:560px;width:800px;height:140px;display:flex;justify-content:center;align-items:center;gap:30px}}
#logo b{{font:700 98px/1 C;color:#eef3f5;letter-spacing:-1px}}#logo svg{{height:126px}}
#line{{position:absolute;top:372px;left:680px;width:560px;height:2px;background:linear-gradient(90deg,transparent,#2fe39b,transparent)}}
.c{{position:absolute;width:52px;height:52px}}#first{{left:48px;top:48px;border-left:3px solid #2fe39b;border-top:3px solid #2fe39b}}#last{{right:48px;bottom:48px;border-right:3px solid #e5343d;border-bottom:3px solid #e5343d}}
body.apart #bg{{display:none}}</style><div id=bg></div>
<div id=logo><svg viewBox="5.500 2.500 23 26"><path fill="#f1f5f7" d="M12 5h5v7h6v5h-6v11h-5V17H6v-5h6z"/><path fill="#2fe39b" d="M18 5h6l4-2-3 6h-7z"/></svg><b>{NAME}</b></div>
<div id=line></div><div class=c id=first></div><div class=c id=last></div>"""
with sync_playwright() as play:
    browser = play.chromium.launch()
    page = browser.new_page(viewport={"width": 1920, "height": 1080})
    here = OUT / "page.html"
    here.write_text(PAGE)
    page.goto(f"file://{here}")
    page.evaluate("document.fonts.load('98px C')")
    page.wait_for_timeout(300)
    page.add_style_tag(content="#logo,#line,.c{visibility:hidden}")
    page.locator("#bg").screenshot(path=OUT / "bg.png")   # then made smaller, so it loads quickly
    page.reload()
    page.wait_for_timeout(300)
    page.evaluate("document.body.className='apart'")
    for one in ("logo", "line", "first", "last"):
        page.locator(f"#{one}").screenshot(path=OUT / f"{one}.png", omit_background=True)
    here.unlink()
    browser.close()
from PIL import Image  # noqa: E402
Image.open(OUT / "bg.png").convert("RGB").resize((960, 540), Image.LANCZOS).save(OUT / "bg.png", optimize=True)
THEME = """# Written by tools/make-startup-menu.py. Places are in percent or from an edge, so it fits every screen.
desktop-image: "bg.png"
desktop-color: "#080a10"
title-text: ""
terminal-left: "0"
terminal-top: "0"
terminal-width: "100%"
terminal-height: "100%"
terminal-border: "0"
terminal-font: "Unifont Regular 16"
+ image {{ top = 48 left = 48 file = "first.png" }}
+ image {{ top = 100%-103 left = 100%-103 file = "last.png" }}
+ image {{ top = {logo} left = 50%-400 file = "logo.png" }}
+ image {{ top = {line} left = 50%-280 file = "line.png" }}
+ boot_menu {{
  left = 50%-{half}
  top = {menu}
  width = {width}
  height = {height}
  item_font = "{big}"
  selected_item_font = "{big}"
  item_color = "#a9b1c4"
  selected_item_color = "#ffffff"
  item_height = {item}
  item_padding = 2
  item_spacing = {space}
  item_icon_space = 22
  icon_width = 0
  icon_height = 0
  selected_item_pixmap_style = "sel_*.png"
  scrollbar = false
}}
+ label {{
  id = "__timeout__"
  left = 0
  top = {first}
  width = 100%
  height = 34
  align = "center"
  color = "#e8edf0"
  font = "{small}"
  text = "It starts by itself in %d seconds"
}}
+ label {{
  left = 0
  top = {second}
  width = 100%
  height = 34
  align = "center"
  color = "#7f889c"
  font = "{small}"
  text = "Arrow keys to choose, Enter to start"
}}
"""
# Secure Boot takes no letters from outside, only the ones in the signed file. Those are
# small, so that menu asks for a smaller picture (see look.cfg) and everything is closer.
(OUT / "open.txt").write_text(THEME.format(small="FW Small Regular 26", big="FW Menu Regular 34", logo="16%", line="34%", menu="40%", half=360, width=720, height="42%", item=62, space=10, first="85%", second="89%"))
(OUT / "secure.txt").write_text(THEME.format(small="Unifont Regular 16", big="Unifont Regular 16", logo="11%", line="36%", menu="41%", half=300, width=600, height="41%", item=42, space=6, first="85%", second="90%"))
