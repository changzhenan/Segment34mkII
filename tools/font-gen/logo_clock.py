"""Generate the 80 px Logo-style chamfered 7-segment clock bitmap font for FR255 MIP."""
from pathlib import Path
from PIL import Image, ImageDraw

FONTS = Path(__file__).resolve().parents[2] / "resources/fonts"


def draw_logo_digit(ch: str, dither: bool = False) -> Image.Image:
    """Draw a 42x80 crisp 1-bit chamfered 7-segment glyph matching Crisp34 MIP's logo."""
    S = 4
    W, H = 42 * S, 80 * S
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)

    t = 11 * S          # segment thickness (11 px)
    g = 3 * S           # diagonal / straight gap between segments (3 px)
    c = 3 * S           # crisp outer corner chamfer (3 px)
    m = H // 2          # vertical midpoint (40 px)
    mt = t // 2         # half thickness (5.5 px)
    diag = t + g        # miter inset

    # True 45-degree mitered 7-segment LCD geometry (outer-wide, inner-beveled, matching logo):
    # A: top horizontal (wide outer top, 45° inward miter at bottom)
    seg_A = [
        (c + g // 2, 0),
        (W - c - g // 2, 0),
        (W - t - g // 2, t),
        (t + g // 2, t),
    ]
    # D: bottom horizontal
    seg_D = [
        (t + g // 2, H - t),
        (W - t - g // 2, H - t),
        (W - c - g // 2, H),
        (c + g // 2, H),
    ]
    # G: middle horizontal (crisp hexagonal bar)
    seg_G = [
        (t, m - mt),
        (W - t, m - mt),
        (W - g - 2 * S, m),
        (W - t, m + mt),
        (t, m + mt),
        (g + 2 * S, m),
    ]
    # F: top-left vertical (45° miter parallel to A & G)
    seg_F = [
        (0, c + g // 2),
        (t, t + g // 2),
        (t, m - mt - g // 2),
        (mt, m - g // 2),
        (0, m - mt),
    ]
    # B: top-right vertical
    seg_B = [
        (W, c + g // 2),
        (W, m - mt),
        (W - mt, m - g // 2),
        (W - t, m - mt - g // 2),
        (W - t, t + g // 2),
    ]
    # E: bottom-left vertical
    seg_E = [
        (0, m + mt),
        (mt, m + g // 2),
        (t, m + mt + g // 2),
        (t, H - t - g // 2),
        (0, H - c - g // 2),
    ]
    # C: bottom-right vertical
    seg_C = [
        (W, m + mt),
        (W, H - c - g // 2),
        (W - t, H - t - g // 2),
        (W - t, m + mt + g // 2),
        (W - mt, m + g // 2),
    ]

    # Signature "3" matching logo's bold angled left bevels on top/mid/bottom bars
    seg_3A = [
        (5 * S, 0),
        (W - c - g // 2, 0),
        (W - t - g // 2, t),
        (2 * S, t),
    ]
    seg_3G = [
        (8 * S, m - mt),
        (W - t, m - mt),
        (W - g - 2 * S, m),
        (W - t, m + mt),
        (6 * S, m + mt),
    ]
    seg_3D = [
        (2 * S, H - t),
        (W - t - g // 2, H - t),
        (W - c - g // 2, H),
        (5 * S, H),
    ]

    # Signature "4" matching logo's slanted diagonal upper-left stroke + pointed crossbar
    seg_4F = [
        (13 * S, 0),
        (24 * S, 0),
        (12 * S, m - mt - g),
        (1 * S, m - mt - g),
    ]
    seg_4G = [
        (1 * S, m - mt),
        (W - t, m - mt),
        (W - g - 2 * S, m),
        (W - t, m + mt),
        (1 * S, m + mt),
    ]

    # Signature "7" with clean slanted left terminal on top bar
    seg_7A = [
        (4 * S, 0),
        (W - c - g // 2, 0),
        (W - t - g // 2, t),
        (1 * S, t),
    ]

    # Clean "1" with subtle top-left slant matching the logo's angular vibe
    seg_1B = [
        (W, 2 * S),
        (W, m - mt),
        (W - mt, m - g // 2),
        (W - t, m - mt - g // 2),
        (W - t, 13 * S),
    ]

    digits = {
        "0": [seg_A, seg_B, seg_C, seg_D, seg_E, seg_F],
        "1": [seg_1B, seg_C],
        "2": [seg_A, seg_B, seg_G, seg_E, seg_D],
        "3": [seg_3A, seg_B, seg_3G, seg_C, seg_3D],
        "4": [seg_4F, seg_B, seg_4G, seg_C],
        "5": [seg_A, seg_F, seg_G, seg_C, seg_D],
        "6": [seg_A, seg_F, seg_G, seg_E, seg_C, seg_D],
        "7": [seg_7A, seg_B, seg_C],
        "8": [seg_A, seg_B, seg_C, seg_D, seg_E, seg_F, seg_G],
        "9": [seg_A, seg_B, seg_C, seg_D, seg_F, seg_G],
        "#": [seg_A, seg_B, seg_C, seg_D, seg_E, seg_F, seg_G],
    }

    if ch == ":":
        cx = W // 2
        r = 6 * S
        for cy in (24 * S, 56 * S):
            d.polygon([
                (cx - r + 2 * S, cy - r),
                (cx + r - 2 * S, cy - r),
                (cx + r, cy - r + 2 * S),
                (cx + r, cy + r - 2 * S),
                (cx + r - 2 * S, cy + r),
                (cx - r + 2 * S, cy + r),
                (cx - r, cy + r - 2 * S),
                (cx - r, cy - r + 2 * S),
            ], fill=255)
    elif ch in digits:
        for poly in digits[ch]:
            d.polygon(poly, fill=255)

    out = im.resize((42, 80), Image.Resampling.BOX).point(lambda v: 255 if v >= 128 else 0)

    if dither:
        px = out.load()
        for y in range(80):
            for x in range(42):
                if px[x, y] and ((x + y) % 2 == 1):
                    px[x, y] = 0
    return out


def build():
    order = ["#", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", ":"]
    src2 = Image.open(FONTS / "segments80_2.png").convert("L")
    ampm_w = src2.width - 503
    ampm = src2.crop((503, 0, src2.width, 80)).point(lambda v: 255 if v >= 128 else 0)

    sheet = Image.new("L", (503 + ampm_w, 80), 0)
    for i, ch in enumerate(order):
        glyph = draw_logo_digit(ch, dither=(ch == "#"))
        sheet.paste(glyph, (i * 42, 0))
    sheet.paste(ampm, (503, 0))
    sheet.save(FONTS / "segments80_logo.png")

    lines = [
        'info face="Segments 80 Logo" size=80 bold=1 italic=0 smooth=0 spacing=2,2',
        f'common lineHeight=80 base=80 scaleW={sheet.width} scaleH=80 pages=1',
        'page id=0 file="segments80_logo.png"',
        'chars count=16',
        'char id=32 x=0 y=0 width=0 height=80 xoffset=0 yoffset=0 xadvance=46 page=0',
    ]
    for i, ch in enumerate(order):
        lines.append(f'char id={ord(ch)} x={i * 42} y=0 width=42 height=80 xoffset=2 yoffset=0 xadvance=46 page=0')
    lines.append(f'char id=65 x=503 y=0 width={ampm_w} height=40 xoffset=2 yoffset=0 xadvance=46 page=0')
    lines.append(f'char id=66 x=503 y=0 width={ampm_w} height=80 xoffset=2 yoffset=0 xadvance=46 page=0')
    lines.append(f'char id=80 x=503 y=40 width={ampm_w} height=40 xoffset=2 yoffset=40 xadvance=46 page=0')
    (FONTS / "segments80_logo.fnt").write_text("\n".join(lines) + "\n")
    print(f"Generated segments80_logo.png ({sheet.width}x80) and segments80_logo.fnt")


if __name__ == "__main__":
    build()
