"""Build solid 1-bit glyphs from Segment34's own MIP artwork (Python + Pillow)."""
from pathlib import Path
import re
from PIL import Image, ImageChops

FONTS = Path(__file__).resolve().parents[2] / 'resources/fonts'


def load(name):
    fnt = (FONTS / (name + '.fnt')).read_text()
    sheet = Image.open(FONTS / re.search(r'file="([^"]+)"', fnt)[1]).convert('L')
    chars = {}
    for line in fnt.splitlines():
        if not line.startswith('char '):
            continue
        m = {k: int(v) for k, v in re.findall(r'(\w+)=(-?\d+)', line)}
        x, y = m['x'], m['y']
        pixels = sheet.crop((x, y, x + m['width'], y + m['height']))
        chars[chr(m['id'])] = pixels, m['xadvance'], m['xoffset'], m['yoffset']
    return chars


def bold(mask, dx, dy):
    # Grow the original stroke to the right and down without blurring its edges.
    result = Image.new('L', (mask.width + dx, mask.height + dy))
    for i in range(dx + 1):
        for j in range(dy + 1):
            shifted = Image.new('L', result.size)
            shifted.paste(mask, (i, j))
            result = ImageChops.lighter(result, shifted)
    return result.point(lambda v: 255 if v >= 128 else 0)


def generate(name, source, height, dx, dy):
    glyphs = []
    artwork = load(source)
    if height == 10:
        # Keep wind bearings and trend arrows when a long row needs the smaller font.
        arrows = load('led_small_lines')
        for code in 'abcdefgh':
            artwork[code] = arrows[code]
    for char, (mask, advance, _, _) in artwork.items():
        # A solid slashed zero closes up at MIP scale. Keep an open counter.
        if char == '0' and height >= 14:
            mask = artwork['O'][0]
        if char in '{|}':
            continue
        if height == 22:
            mask = mask.resize((round(mask.width * 11 / 9), height - dy), Image.Resampling.NEAREST)
        elif height == 10 and char in 'abcdefgh':
            mask = mask.resize((7, height), Image.Resampling.NEAREST)
        elif mask.height != height - dy:
            mask = mask.resize((mask.width, height - dy), Image.Resampling.NEAREST)
        img = bold(mask, dx, dy)
        gap = 1 if height == 10 else 2
        width = img.width + gap
        if char == ' ':
            width = max(width, advance)
        if char.isdigit():
            width = {10: 8, 16: 12, 22: 15}[height]
        glyphs.append((char, img, width))
    sheet = Image.new('L', (sum(i.width + 1 for _, i, _ in glyphs), height))
    lines = [f'info face="{name}" size={height} bold=1 italic=0 smooth=0 spacing=1,1',
             f'common lineHeight={height} base={height} scaleW={sheet.width} scaleH={height} pages=1',
             f'page id=0 file="{name}.png"', f'chars count={len(glyphs)}']
    x = 0
    for char, img, advance in glyphs:
        sheet.paste(img, (x, 0))
        offset = (advance - img.width) // 2
        lines.append(f'char id={ord(char)} x={x} y=0 width={img.width} height={height} '
                     f'xoffset={offset} yoffset=0 xadvance={advance} page=0')
        x += img.width + 1
    sheet.save(FONTS / (name + '.png'))
    (FONTS / (name + '.fnt')).write_text('\n'.join(lines) + '\n')


def generate_date_bold(name='dateBold'):
    """Generate a 14 px solid 2-px-stroke font from led_small_lines, preserving exact advances."""
    artwork = load('led_small_lines')
    height = 14
    glyphs = []
    for char, (mask, advance, xoff, _) in artwork.items():
        if char == '0':
            mask = artwork['O'][0]
        img = bold(mask, 1, 1)
        # Preserve original xadvance so date width and 24-px seconds partial-update clip stay exact.
        new_adv = max(advance, img.width + 1)
        if char.isdigit():
            new_adv = 12
        glyphs.append((char, img, new_adv))
    sheet = Image.new('L', (sum(i.width + 1 for _, i, _ in glyphs), height))
    lines = [f'info face="{name}" size={height} bold=1 italic=0 smooth=0 spacing=1,1',
             f'common lineHeight={height} base={height} scaleW={sheet.width} scaleH={height} pages=1',
             f'page id=0 file="{name}.png"', f'chars count={len(glyphs)}']
    x = 0
    for char, img, advance in glyphs:
        sheet.paste(img, (x, 0))
        offset = max(0, (advance - img.width) // 2)
        lines.append(f'char id={ord(char)} x={x} y=0 width={img.width} height={height} '
                     f'xoffset={offset} yoffset=0 xadvance={advance} page=0')
        x += img.width + 1
    sheet.save(FONTS / (name + '.png'))
    (FONTS / (name + '.fnt')).write_text('\n'.join(lines) + '\n')


def generate_bottom_label(name='bottomLabel'):
    """Generate an 8 px tall, thickened-horizontal MIP label font from smol with compact advances."""
    artwork = load('smol')
    height = 8
    glyphs = []
    for char, (mask, advance, _, _) in artwork.items():
        if char in '{|}':
            continue
        # Crop smol's 7 px active ink rows, then thicken vertically by +1 px to fill 8 px cleanly
        # while keeping xadvance compact so 3-column and 4-column labels never collide.
        ink = mask.crop((0, 0, mask.width, min(7, mask.height)))
        img = bold(ink, 0, 1)
        if img.height > height:
            img = img.crop((0, 0, img.width, height))
        glyphs.append((char, img, advance))
    sheet = Image.new('L', (sum(i.width + 1 for _, i, _ in glyphs), height))
    lines = [f'info face="{name}" size={height} bold=1 italic=0 smooth=0 spacing=1,1',
             f'common lineHeight={height} base={height} scaleW={sheet.width} scaleH={height} pages=1',
             f'page id=0 file="{name}.png"', f'chars count={len(glyphs)}']
    x = 0
    for char, img, advance in glyphs:
        sheet.paste(img, (x, 0))
        lines.append(f'char id={ord(char)} x={x} y=0 width={img.width} height={img.height} '
                     f'xoffset=0 yoffset=0 xadvance={advance} page=0')
        x += img.width + 1
    sheet.save(FONTS / (name + '.png'))
    (FONTS / (name + '.fnt')).write_text('\n'.join(lines) + '\n')


if __name__ == '__main__':
    generate('topLabel', 'storre', 10, 1, 0)
    generate('topRow', 'led_small_lines', 16, 1, 1)
    generate('topValue', 'led_small_lines', 22, 2, 2)
    generate_date_bold()
    generate_bottom_label()
