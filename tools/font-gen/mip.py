"""Build native-resolution MIP digits and patterns."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops
from top import FONTS, load


def save(name, height, chars):
    width = sum(im.width + 1 for im, *_ in chars.values())
    sheet = Image.new('L', (width, height))
    lines = [f'info face="{name}" size={height} bold=1 italic=0 smooth=0 spacing=1,1',
             f'common lineHeight={height} base={height} scaleW={width} scaleH={height} pages=1',
             f'page id=0 file="{name}.png"', f'chars count={len(chars)}']
    x = 0
    for c, (im, advance, dx, dy) in chars.items():
        sheet.paste(im, (x, 0))
        lines.append(f'char id={ord(c)} x={x} y=0 width={im.width} height={im.height} '
                     f'xoffset={dx} yoffset={dy} xadvance={advance} page=0')
        x += im.width + 1
    sheet.save(FONTS / (name + '.png'))
    (FONTS / (name + '.fnt')).write_text('\n'.join(lines) + '\n')


def digit(c, w, h, t):
    # Snap the seven bevelled segments to the target pixel grid.
    im = Image.new('L', (w, h))
    d = ImageDraw.Draw(im)
    mid = (h - t) // 2
    active = ('abcdef','bc','abged','abgcd','fgbc','afgcd','afegcd','abc','abcdefg','abfgcd')[int(c)]
    for part, y in [('a', 0), ('g', mid), ('d', h-t)]:
        if part in active:
            d.polygon([(2,y),(w-3,y),(w-2,y+t//2),(w-3,y+t-1),(2,y+t-1),(1,y+t//2)],255)
    for part, x, y0, y1 in [('f',0,1,mid),('b',w-t,1,mid),
                             ('e',0,mid+t-1,h-2),('c',w-t,mid+t-1,h-2)]:
        if part not in active:
            continue
        if c == '4' and part == 'f':
            d.polygon([(w//3,0),(w//3+t-1,0),(t-1,mid-1),(0,mid-1)],255)
        else:
            end = x+t-1 if x else x
            inner = x if x else x+t-1
            d.polygon([(end,y0),(inner,y0+t-1),(inner,y1-t+1),(end,y1)],255)
    if c == '0':
        for x in (0,w-t):
            d.rectangle((x,mid-1,x+t-1,mid+t),255)
    return im


def pattern(mask, outline):
    if outline:
        eroded = ImageOps.expand(mask, 1).filter(ImageFilter.MinFilter(3)).crop((1,1,mask.width+1,mask.height+1))
        edge = ImageChops.subtract(mask, eroded)
        if mask.height <= 20:
            for y in range(mask.height):
                for x in range(mask.width):
                    if (x+y) % 2:
                        edge.putpixel((x,y),0)
        return edge
    result = mask.copy()
    for y in range(mask.height):
        for x in range(mask.width):
            if (x + y) % 4:
                result.putpixel((x,y), 0)
    return result


def generate():
    patterns = {' ': (Image.new('L', (1,80)), 46, 0, 0)}
    for name, source, w, h, t, advance, keys in [
        ('logo20','led_lines',14,20,3,18,'EF'),
        ('logo13','led_small_lines',9,13,2,12,'GH')]:
        chars = load(source)
        for c in '0123456789':
            chars[c] = digit(c,w,h,t), advance, (advance-w)//2, 0
        save(name, h, chars)
        step = 3 if h == 20 else 2
        light = chars['#'][0].copy()
        for y in range(h):
            for x in range(w):
                if (x//step + y//step) % 2:
                    light.putpixel((x,y),0)
        patterns[keys[0]] = light, advance, (advance-w)//2, 0
        patterns[keys[1]] = pattern(chars['8'][0], True), advance, (advance-w)//2, 0
    for i, name in enumerate(['segments80','segments80_2','segments80_logo']):
        glyph = load(name)['8'][0].point(lambda v: 255 if v >= 128 else 0)
        for variant in range(2):
            patterns[str(2*i+variant)] = pattern(glyph, variant), 46, 2, 0
    save('mipPatterns', 80, patterns)


if __name__ == '__main__':
    generate()
