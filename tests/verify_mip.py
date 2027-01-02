"""Validate settings and MkII font metrics, then draw synthetic FR255 samples."""
from functools import lru_cache
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "resources/fonts"
FACES = (("led", "led_inbetween", "led_lines", "logo20"),
         ("led_small", "led_small_readable", "led_small_lines", "logo13"))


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
    excluded = {"clockOutlineStyle", "clockGradientOverlay", "aodStyle", "aodFieldShows",
                "aodRightFieldShows", "aodAlignment"}
    fields = {e.get("propertyKey").split(".")[-1] for e in settings.iter("setting")}
    assert not excluded.intersection(fields | set(props))
    assert {"clockFont", "showSeconds", "alwaysShowSeconds", "nightColorTheme"} <= fields
    for key, default, options in (
        ("bottomStyle", "3", ["settings_dots", "settings_blended", "settings_lines_highest_contrast", "bottomLogo"]),
        ("clockPattern", "0", ["patClassic", "patLight", "patOutline"]),
        ("dataPattern", "1", ["patClassic", "patLight", "patOutline"]),
        ("bottomSize", "0", ["bottom_large", "bottom_small"]),
    ):
        setting = settings.findall(f".//setting[@propertyKey='@Properties.{key}']")
        assert len(setting) == 1 and props[key] == default
        entries = [(x.get("value"), x.text) for x in setting[0].iter("listEntry")]
        assert sorted(entries) == [(str(i), "@Strings." + option) for i, option in enumerate(options)]
    assert [props[k] for k in ("topPartShows", "sunriseFieldShows", "sunsetFieldShows")] == ["4", "39", "40"]
    assert props["colorTheme"] == "11" and props["clockFont"] == "2" and props["showDataBg"] == "true" and props["showClockBg"] == "true"
    themes = {e.get("id"): e.text for e in ET.parse(ROOT / "disp-resources/mip/themes.xml").getroot()}
    for tid in ("theme_24", "theme_25", "theme_26", "theme_27"):
        tokens = themes[tid].split()
        assert len(tokens) == 13, (tid, tokens)
        for tok in tokens:
            assert tok == "#TRANSP" or re.fullmatch(r"#(?:00|55|AA|FF){3}", tok), (tid, tok)
    for key, expected in (("singleTopShows", "55"), ("weatherLine1Shows", "49"), ("weatherLine2Shows", "50")):
        entries = settings.findall(f".//setting[@propertyKey='@Properties.{key}']//listEntry")
        assert props[key] == expected and sum(x.get("value") == expected for x in entries) == 1
    top = settings.findall(".//setting[@propertyKey='@Properties.topPartShows']//listEntry")
    assert {int(x.get("value")): x.text for x in top} == {
        4: "@Strings.top_rows", 3: "@Strings.top_large", 0: "@Strings.settings_two_small_data",
        1: "@Strings.settings_two_small_data_fields", 2: "@Strings.settings_histogram_graph"}
    default = ET.parse(ROOT / "resources/strings/strings.xml").getroot()
    default_strings = {e.get("id"): e.text for e in default}
    keys = {(e.get("id"), e.get("scope")) for e in default}
    used_settings = set(re.findall(r"@Strings\.([A-Za-z0-9_]+)", (ROOT / "resources/settings/settings.xml").read_text()))
    for p in ROOT.glob("resources*/**/strings.xml"):
        localized = ET.parse(p).getroot()
        extra = {(e.get("id"), e.get("scope")) for e in localized} - keys
        assert not extra, (p, extra)
        assert not re.search(r"AMOLED|\bAOD\b|Always On", p.read_text(), re.I), p
        strings = {e.get("id"): e.text for e in localized}
        assert strings["AppName"] == "Crisp34 MIP" and strings["top_large"]
        assert strings["top_rows"] and strings["top_center"]
        for key in ("LABEL_DAWN_1", "LABEL_DUSK_1"):
            val = strings.get(key, default_strings[key])
            assert sum(font("topLabel")[c][1] for c in val) <= 57
        assert all(strings["bottom_" + k] for k in ("style", "size", "large", "small"))
    assert used_settings <= set(default_strings)
    assert not re.search(r"<iq:language>zh[st]", (ROOT / "manifest.xml").read_text())
    notice = ET.parse(ROOT / "resources/strings/strings.xml").find(".//string[@id='mit_notice']")
    assert notice.text.split() == (ROOT / "LICENSE").read_text().split()
    assert settings.find(".//setting[@prompt='@Strings.mit_notice']/settingConfig").get("readonly") == "true"


ROW_LIMITS = (70, 143, 182)
ROW_CENTERS = (24, 43, 62)
DEFAULT_ROWS = ("e17:46", "16C a4 27%", "PARTLY CLOUDY")


def fit_row(row, text):
    for face in ("topRow", "topLabel", "smol"):
        if sum(font(face)[c][1] for c in text) <= ROW_LIMITS[row]:
            return face, text
    return "topRow", "--"


@lru_cache(None)
def mip_themes():
    return {e.get("id"): e.text.split() for e in ET.parse(ROOT / "disp-resources/mip/themes.xml").getroot()}


def simulate_fr255_mip(img_rgba):
    """Illustrative muted palette only. No physical display calibration."""
    out = Image.new("RGBA", img_rgba.size)
    px, opx = img_rgba.load(), out.load()
    for y in range(img_rgba.height):
        for x in range(img_rgba.width):
            r, g, b, a = px[x, y]
            if a == 0:
                opx[x, y] = (0, 0, 0, 0)
                continue
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            r2 = lum + (r - lum) * 0.58
            g2 = lum + (g - lum) * 0.58
            b2 = lum + (b - lum) * 0.58
            if r > 200 and g > 200 and b < 80:
                r2 *= 0.88
                g2 *= 0.92
                b2 += 12
            opx[x, y] = (
                int(max(0, min(255, 32 + (r2 / 255.0) * 168))),
                int(max(0, min(255, 37 + (g2 / 255.0) * 169))),
                int(max(0, min(255, 34 + (b2 / 255.0) * 164))),
                255,
            )
    return out


def preview(size, style, background, left="06:28", right="17:46", rows=None, theme_id="theme_11", show_clock_bg=False,
            clock_pattern=0, data_pattern=1, time="16:34", seconds="42"):
    colors = mip_themes()[theme_id]
    bg, clock_col, clock_bg, _, data_val, field_bg, field_lbl, date_col, _, _, stress_col, body_col, _ = colors
    batt_frame = "#000000" if bg.upper() == "#FFFFFF" else "#AAAAAA"
    canvas = Image.new("RGB", (260, 260), bg)

    def draw(name, s, x, y, color=data_val, align="left"):
        glyphs = font(name)
        width = sum(glyphs[c][1] for c in s)
        x -= {"left": 0, "center": width // 2, "right": width}[align]
        for c in s:
            mask, advance, dx, dy = glyphs[c]
            canvas.paste(color, (x+dx, y+dy, x+dx+mask.width, y+dy+mask.height), mask)
            x += advance

    if rows is not None:
        for row, value in enumerate(rows):
            name, text = fit_row(row, value)
            height = {"topRow": 16, "topLabel": 10, "smol": 13}[name]
            draw(name, text, 130, ROW_CENTERS[row] - height//2, clock_col if row == 0 else data_val, "center")
    else:
        for side, title, number in ((-1, "S RISE", left), (1, "S SET", right)):
            if number is None:
                continue
            if left is None or right is None:
                side = 0
            draw("topLabel", title, 130 + side*32, 27, date_col, "center")
            draw("topValue", number or "--", 130 + side*41, 43, data_val, "center")
    if show_clock_bg:
        if clock_pattern:
            cell = "4" if clock_pattern == 1 else "5"
            draw("mipPatterns", cell*2+" "+cell*2, 130, 76, clock_bg, "center")
        else:
            draw("segments80_logo", "#####", 130, 76, clock_bg, "center")
    draw("segments80_logo", time, 130, 76, clock_col, "center")
    d = ImageDraw.Draw(canvas)
    d.rectangle((12, 137, 15, 156), stress_col)
    d.rectangle((244, 89, 247, 156), body_col)
    draw("dateBold", "SAT, 2 JAN 2027", 20, 161, date_col)
    draw("dateBold", seconds, 240, 161, date_col, "right")
    face = FACES[size][style]
    for x, n, title, value in [(65, 3, "RECOV HRS:", "18"), (130, 4, "HR:", "72"),
                               (195, 3, "WEEK MIN:", "126"), (130, 5, "", "12840")]:
        if title:
            draw("bottomLabel", title, x, 180, field_lbl, "center")
        y = (192 if title else 215) + (3 if size else 0)
        if background:
            if data_pattern == 0:
                draw(face, "#"*n, x, y, field_bg, "center")
            else:
                char = ("GH" if size else "EF")[data_pattern-1]
                draw("mipPatterns", char*(n if data_pattern == 1 else len(value)), x, y, field_bg, "center")
        draw(face, value, x, y, data_val, "center")
    draw("icons", "B", 130, 235, batt_frame, "center")
    draw("smol", "|"*15, 119, 238, data_val)
    mask = Image.new("L", canvas.size)
    ImageDraw.Draw(mask).ellipse((0, 0, 259, 259), fill=255)
    canvas.putalpha(mask)
    return canvas


def verify_rows():
    for row, text in enumerate(DEFAULT_ROWS):
        assert fit_row(row, text) == ("topRow", text)
        assert (130 - ROW_CENTERS[row] + 8)**2 + ((ROW_LIMITS[row] + 1)//2)**2 <= 120**2
    for rows in (DEFAULT_ROWS, ("a06:28", "-18C g12 100%", "CLOUDY CHANCE OF RAIN SNOW"),
                 ("88888", "100%", "HEAVY RAIN SNOW"), ("--", "", "")):
        img = preview(0, 2, True, rows=rows).convert("L")
        for center, text in zip(ROW_CENTERS, rows):
            bounds = img.crop((0, center-8, 260, center+8)).getbbox()
            if text:
                assert bounds and abs(bounds[0] + bounds[2] - 260) <= 3
            else:
                assert not bounds
            assert not img.crop((0, center+8, 260, center+11)).getbbox()
    assert fit_row(1, "-18C g12 100%")[0] == "topRow"
    assert fit_row(0, "12345678901234567890")[1] == "--"
    for face in ("topRow", "topLabel"):
        assert all(font(face)[c][0].getbbox() for c in "abcdefgh0123456789%:")
    assert not preview(0, 2, True, rows=("", "", "")).convert("L").crop((0, 0, 260, 76)).getbbox()


def verify_top():
    # Both five digits and HH:MM must fit inside a 10 px circular inset.
    for name, height, span, offset, y, examples in (
        ("topValue", 22, 75, 41, 40, ["23:59", "00:00", "88888", "--", "-12C"]),
        ("topLabel", 10, 57, 32, 27, ["S RISE", "S SET", "RECOV", "ANOCHER"]),
    ):
        glyphs = font(name)
        for value in examples:
            width = sum(glyphs[c][1] for c in value)
            assert width <= span
            assert (offset + (width + 1)//2)**2 + (130 - y)**2 <= 120**2
            assert 2 * offset > width and y + height < 76
            for c in value:
                mask, advance, dx, dy = glyphs[c]
                assert mask.height == height and dx + mask.width <= advance
                assert set(mask.tobytes()) <= {0, 255}
                assert c == " " or mask.getbbox()
    assert font("topValue")["0"][0].getpixel((6, 11)) == 0
    for left, right in (("88:88", None), (None, "88:88"), (None, ""), ("", None)):
        values = preview(0, 2, True, left, right).convert("L").crop((0, 43, 260, 65))
        x0, _, x1, _ = values.getbbox()
        assert abs(x0 + x1 - 260) <= 2
    assert not preview(0, 2, True, None, None).convert("L").crop((0, 0, 260, 76)).getbbox()


def verify_mip_polish():
    # Bold date/seconds font keeps exact 12 px digit advance for the 24 px partial-update clip.
    db = font("dateBold")
    for c in "0123456789":
        mask, adv, dx, dy = db[c]
        assert mask.height == 14 and adv == 12 and dx + mask.width <= adv
        assert set(mask.tobytes()) <= {0, 255}
    assert sum(db[c][1] for c in "TUE, 29 DEC 2026") == 168
    assert sum(db[c][1] for c in "88") == 24
    # Bold 8 px bottom labels must fit 3-col (62 px) and 4-col (83 px) cells without collisions.
    bl = font("bottomLabel")
    for text, limit in (("RECOV HRS:", 60), ("W BIKE KM:", 60), ("WEEK MIN:", 60), ("NEXT SUN EVNT:", 82)):
        w = sum(bl[c][1] for c in text)
        assert w <= limit, (text, w, limit)
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:":
        mask, adv, dx, dy = bl[c]
        assert mask.height == 8 and set(mask.tobytes()) <= {0, 255}
    # Side bars (4 px wide at x=12..15 and x=244..247) stay inside the 260 px circle at y=76.
    for x in (12, 247):
        assert (x - 130) ** 2 + (76 - 130) ** 2 < 130 ** 2
    # Logo 7-segment clock font matches segments80 cell metrics (42x80, advance 46) in crisp 1-bit.
    lc = font("segments80_logo")
    for c in "#0123456789:B":
        mask, adv, dx, dy = lc[c]
        assert mask.height == 80 and adv == 46 and mask.getbbox() and set(mask.tobytes()) <= {0, 255}
    for c in "AP":
        mask, adv, dx, dy = lc[c]
        assert mask.height == 40 and adv == 46 and mask.getbbox() and set(mask.tobytes()) <= {0, 255}


if __name__ == "__main__":
    verify_settings()
    verify_top()
    verify_rows()
    verify_mip_polish()
    samples = set()
    for size, family in enumerate(FACES):
        for style, name in enumerate(family):
            for c in "0123456789#":
                mask, advance, dx, dy = font(name)[c]
                assert mask.getbbox() and advance == (12 if size else 18)
                assert mask.height == (13 if size else 20)
            for background in (False, True):
                img = preview(size, style, background, rows=DEFAULT_ROWS, show_clock_bg=True)
                samples.add(img.tobytes())
    assert len(samples) == 16
    for size in (0, 1):
        for pattern in (0, 1, 2):
            sample = preview(size, 3, True, rows=("e17:46", "-18C g12 100%", "PARTLY CLOUDY"),
                             show_clock_bg=True, clock_pattern=pattern, data_pattern=pattern)
            assert sample.getbbox()
    for e in ET.parse(ROOT / "resources/strings/strings.xml").getroot():
        if e.get("id", "").startswith("WEATHER_"):
            assert fit_row(2, e.text)[0] == "topRow", e.text
    for face in ("logo20", "logo13"):
        mask = font(face)["0"][0]
        assert not mask.getpixel((mask.width//2, mask.height//2))
        assert sum(bool(mask.getpixel((x,mask.height//2))) for x in range(mask.width)) == (6 if face == "logo20" else 4)
    for c, original in (("E", "logo20"), ("G", "logo13")):
        count = lambda bitmap: sum(bool(p) for p in bitmap.tobytes())
        assert 0.4 <= count(font("mipPatterns")[c][0]) / count(font(original)["#"][0]) <= 0.6
    for x,y in ((39,211),(220,211),(116,250),(143,250)):
        assert (x-129.5)**2 + (y-129.5)**2 <= 122**2
    print("PASS: 8 fonts, 16 style/size/background combinations, independent patterns, compact weather and round layout")
