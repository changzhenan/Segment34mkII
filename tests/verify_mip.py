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
    excluded = {"clockOutlineStyle", "clockGradientOverlay", "aodStyle", "aodFieldShows",
                "aodRightFieldShows", "aodAlignment"}
    fields = {e.get("propertyKey").split(".")[-1] for e in settings.iter("setting")}
    assert not excluded.intersection(fields | set(props))
    assert {"clockFont", "showSeconds", "alwaysShowSeconds", "nightColorTheme"} <= fields
    for key, default, options in (
        ("bottomStyle", "2", ["settings_dots", "settings_blended", "settings_lines_highest_contrast"]),
        ("bottomSize", "0", ["bottom_large", "bottom_small"]),
    ):
        setting = settings.findall(f".//setting[@propertyKey='@Properties.{key}']")
        assert len(setting) == 1 and props[key] == default
        entries = [(x.get("value"), x.text) for x in setting[0].iter("listEntry")]
        assert entries == [(str(i), "@Strings." + option) for i, option in enumerate(options)]
    assert [props[k] for k in ("topPartShows", "sunriseFieldShows", "sunsetFieldShows")] == ["4", "39", "40"]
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
        if p.parents[1].name in ("resources-zhs", "resources-zht"):
            missing = (used_settings - {"mit_notice"}) - set(strings)
            assert not missing, (p, sorted(missing))
            # Watch-screen labels must stay inherited ASCII so MIP bitmap fonts never render missing glyphs.
            non_settings = {e.get("id") for e in localized if e.get("scope") != "settings"}
            assert non_settings == {"AppName"}, (p, non_settings)
    notice = ET.parse(ROOT / "resources/strings/strings.xml").find(".//string[@id='mit_notice']")
    assert notice.text.split() == (ROOT / "LICENSE").read_text().split()
    assert settings.find(".//setting[@prompt='@Strings.mit_notice']/settingConfig").get("readonly") == "true"


ROW_LIMITS = (70, 143, 182)
ROW_CENTERS = (24, 43, 62)
DEFAULT_ROWS = ("e17:46", "16C, a4, 27%", "PARTLY CLOUDY")


def fit_row(row, text):
    for face in ("topRow", "topLabel", "smol"):
        if sum(font(face)[c][1] for c in text) <= ROW_LIMITS[row]:
            return face, text
    return "topRow", "--"


def preview(size, style, background, left="06:28", right="17:46", rows=None):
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

    if rows is not None:
        for row, value in enumerate(rows):
            name, text = fit_row(row, value)
            height = {"topRow": 16, "topLabel": 10, "smol": 13}[name]
            draw(name, text, 130, ROW_CENTERS[row] - height//2, yellow if row == 0 else white, "center")
    else:
        for side, title, number in ((-1, "S RISE", left), (1, "S SET", right)):
            if number is None:
                continue
            if left is None or right is None:
                side = 0
            draw("topLabel", title, 130 + side*32, 27, yellow, "center")
            draw("topValue", number or "--", 130 + side*41, 43, white, "center")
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


def verify_rows():
    for row, text in enumerate(DEFAULT_ROWS):
        assert fit_row(row, text) == ("topRow", text)
        assert (130 - ROW_CENTERS[row] + 8)**2 + ((ROW_LIMITS[row] + 1)//2)**2 <= 120**2
    for rows in (DEFAULT_ROWS, ("a06:28", "-18C, g12, 100%", "CLOUDY CHANCE OF RAIN SNOW"),
                 ("88888", "100%", "HEAVY RAIN SNOW"), ("--", "", "")):
        img = preview(0, 2, True, rows=rows).convert("L")
        for center, text in zip(ROW_CENTERS, rows):
            bounds = img.crop((0, center-8, 260, center+8)).getbbox()
            if text:
                assert bounds and abs(bounds[0] + bounds[2] - 260) <= 3
            else:
                assert not bounds
            assert not img.crop((0, center+8, 260, center+11)).getbbox()
    assert fit_row(1, "-18C, g12, 100%")[0] == "topLabel"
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


if __name__ == "__main__":
    verify_settings()
    verify_top()
    verify_rows()
    samples = set()
    for size, family in enumerate(FACES):
        for style, name in enumerate(family):
            for c in "0123456789#":
                mask, advance, dx, dy = font(name)[c]
                assert mask.getbbox() and advance == (12 if size else 18)
                assert mask.height == (13 if size else 20)
            for background in (False, True):
                img = preview(size, style, background, rows=DEFAULT_ROWS)
                samples.add(img.tobytes())
                if not size and not background:
                    img.save(ROOT / "docs/store" / (("dots","blended","lines")[style]+".png"))
    assert len(samples) == 12
    print("PASS: single-field top row, weather rows, large top fields, round inset, Lines + Large defaults, localized controls, MIT notice, six fonts and twelve distinct bitmap samples")
