"""Validate settings and MkII font metrics, then draw synthetic FR255 samples."""
from functools import lru_cache
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "resources/fonts"
FACES = (("led", "led_inbetween", "led_lines"),
         ("led_small", "led_small_readable", "led_small_lines"))


@lru_cache(None)
def font(name):
    source = (FONTS / (name + ".fnt")).read_text()
    bitmap = Image.open(FONTS / re.search('file="([^"]+)"', source)[1]).convert("L")
    result = {}
    for line in source.splitlines():
        if not line.startswith("char "):
            continue
        m = {key: int(val) for key, val in re.findall(r"(\w+)=(-?\d+)", line)}
        x, y = m["x"], m["y"]
        mask = bitmap.crop((x, y, x + m["width"], y + m["height"]))
        result[chr(m["id"])] = mask, m["xadvance"], m["xoffset"], m["yoffset"]
    return result


def verify_settings():
    props = {p.get("id"): p.text for p in ET.parse(ROOT / "resources/settings/properties.xml").getroot()}
    settings = ET.parse(ROOT / "resources/settings/settings.xml")
    for key, default, options in (
        ("bottomStyle", "2", ["settings_dots", "settings_blended", "settings_lines_highest_contrast"]),
        ("bottomSize", "0", ["bottom_large", "bottom_small"]),
    ):
        setting = settings.findall(f".//setting[@propertyKey='@Properties.{key}']")
        assert len(setting) == 1 and props[key] == default
        entries = [(x.get("value"), x.text) for x in setting[0].iter("listEntry")]
        assert entries == [(str(i), "@Strings." + option) for i, option in enumerate(options)]
    for p in ROOT.glob("resources*/**/strings.xml"):
        strings = {e.get("id"): e.text for e in ET.parse(p).getroot()}
        assert strings["AppName"] == "Crisp34 MIP"
        assert all(strings["bottom_" + k] for k in ("style", "size", "large", "small"))
    notice = ET.parse(ROOT / "resources/strings/strings.xml").find(".//string[@id='mit_notice']")
    assert notice.text.split() == (ROOT / "LICENSE").read_text().split()
    assert settings.find(".//setting[@prompt='@Strings.mit_notice']/settingConfig").get("readonly") == "true"


def preview(size, style, background):
    canvas = Image.new("RGB", (260, 260))
    white, yellow, dim, label = "#ffffff", "#ffff00", "#005555", "#55aaaa"

    def draw(name, s, x, y, color=white, align="left"):
        glyphs = font(name)
        width = sum(glyphs[c][1] for c in s)
        x -= {"left": 0, "center": width // 2, "right": width}[align]
        for c in s:
            mask, advance, dx, dy = glyphs[c]
            canvas.paste(color, (x+dx, y+dy, x+dx+mask.width, y+dy+mask.height), mask)
            x += advance

    draw("xsmol", "S RISE:", 110, 8, label, "right")
    draw("xsmol", "S SET:", 150, 8, label)
    draw("smol", "06:28", 110, 17, white, "right")
    draw("smol", "17:46", 150, 17)
    draw("moon", "3", 130, 6, white, "center")
    draw("led_small_lines", "16C, a4, 27%", 130, 34, white, "center")
    draw("led_small_lines", "PARTLY CLOUDY", 130, 55, white, "center")
    draw("segments80", "#####", 131, 76, dim, "center")
    draw("segments80", "16:34", 131, 76, yellow, "center")
    d = ImageDraw.Draw(canvas)
    d.rectangle((9, 137, 11, 156), "#ffaa00")
    d.rectangle((248, 92, 250, 156), "#00aaff")
    draw("led_small_lines", "TUE, 29 DEC 2026", 16, 164, yellow)
    draw("led_small_lines", "42", 246, 164, yellow, "right")
    face = FACES[size][style]
    advance = font(face)["0"][1]
    for x, n, title, value in [(56, 3, "RECOV HRS:", "18"), (130, 4, "HR:", "72"),
                               (203, 3, "WEEK MIN:", "126"), (130, 5, "", "12840")]:
        if title:
            draw("xsmol", title, x-9*n+3, 185, label)
        half = n*advance // 2
        y = (196 if title else 222) + (3 if size else 0)
        adj = 3 if title else 0
        if background:
            draw(face, "#"*n, x-half+adj, y, dim)
        draw(face, value, x+half-1+adj, y, white, "right")
    draw("icons", "B", 130, 242, "#555555", "center")
    draw("smol", "|"*15, 119, 245)
    mask = Image.new("L", canvas.size)
    ImageDraw.Draw(mask).ellipse((0, 0, 259, 259), fill=255)
    canvas.putalpha(mask)
    return canvas


if __name__ == "__main__":
    verify_settings()
    samples = set()
    for size, family in enumerate(FACES):
        for style, name in enumerate(family):
            for c in "0123456789#":
                mask, advance, dx, dy = font(name)[c]
                assert mask.getbbox() and advance == (12 if size else 18)
                assert mask.height == (13 if size else 20)
            for background in (False, True):
                img = preview(size, style, background)
                samples.add(img.tobytes())
                if not size and not background:
                    img.save(ROOT / "docs/store" / (("dots","blended","lines")[style]+".png"))
    assert len(samples) == 12
    print("PASS: Lines + Large defaults, localized controls, MIT notice, six fonts and twelve distinct bitmap samples")
