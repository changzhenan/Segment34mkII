"""Offline FR255 bitmap regression tests. No device data or system fonts."""
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw
from clear import load

ROOT = Path(__file__).resolve().parents[2]
load = lru_cache(None)(load)
white, yellow, cyan = '#FFFFFF', '#FFFF00', '#00FFFF'


def measure(face, text):
    return sum(load(face)[letter][1] for letter in text)


def render(old=False, edge=False, sleep=False):
    screen = Image.new('RGB', (260, 260))
    d = ImageDraw.Draw(screen)
    def text(x, y, face, value, color=white, align='center'):
        width = measure(face, value)
        x -= {'left': 0, 'center': width // 2, 'right': width}[align]
        for letter in value:
            mask, advance, ox, oy = load(face)[letter]
            screen.paste(color, (x + ox, y + oy, x + ox + mask.width, y + oy + mask.height), mask)
            x += advance

    weather = ['16C, a4, 27%', 'PARTLY CLOUDY']
    clock = '08:38' if edge else '16:34'
    times = ['06:28', '17:46']
    if old:
        dim = '#005555'
        for x, align, title, value in zip((110, 150), ('right', 'left'), ('S RISE:', 'S SET:'), times):
            text(x, 8, 'xsmol', title, '#55AAAA', align)
            text(x, 17, 'smol', value, white, align)
        text(130, 6, 'moon', '3')
        text(130, 34, 'led_small_lines', weather[0])
        text(130, 55, 'led_small_lines', weather[1])
        text(131, 76, 'segments80', '#####', dim)
        text(131, 76, 'segments80', clock, yellow)
        d.rectangle((9, 137, 11, 156), '#FFAA00')
        d.rectangle((248, 92, 250, 156), '#00AAFF')
        text(16, 164, 'led_small_lines', 'TUE, 29 DEC 2026', yellow, 'left')
        text(246, 164, 'led_small_lines', '42', yellow, 'right')
        for x, n, title, value in [(55, 3, 'RECOV HRS:', '9'), (130, 4, 'HR:', '72'), (205, 3, 'WEEK MIN:', '126')]:
            text(x - 9*n + 3, 185, 'xsmol', title, '#55AAAA', 'left')
            text(x - 9*n + 3, 196, 'led', '#' * n, dim, 'left')
            text(x + 9*n + 2, 196, 'led', value, white, 'right')
        text(130, 222, 'led', '#####', dim)
        text(174, 222, 'led', '12840', white, 'right')
        text(130, 242, 'icons', 'B', '#555555')
        text(119, 245, 'smol', '|' * 15, white, 'left')
    else:
        for x, label, value in zip((-1, 1), ('RISE', 'SET'), times):
            text(130 + 28*x, 17, 'clearLabel', label, yellow)
            text(130 + 38*x, 26, 'clearText', '--' if sleep else value)
        text(130, 19, 'moon', '3')
        if sleep:
            text(130, 43, 'clearText', 'BAT 75%')
            text(130, 60, 'clearText', 'STEPS 128%')
        else:
            for y, limit, line in zip((43, 60), (166, 196), weather):
                face = 'clearText' if measure('clearText', line) <= limit else 'clearLabel'
                text(130, y + (3 if face == 'clearLabel' else 0), face, line)
        text(130, 77, 'segments80narrow', clock)
        d.rectangle((14, 97, 16, 156), yellow)
        d.rectangle((243, 109, 245, 156), cyan)
        text(130, 161, 'clearText', 'TUE, 29 DEC', yellow)
        if not sleep:
            text(239, 161, 'clearText', '42', yellow, 'right')
        values = ('188', '100', '100') if edge else ('72', '81', '25')
        for x, title, value in zip((72, 130, 188), ('HR', 'B.BAT', 'STRESS'), values):
            text(x, 180, 'clearLabel', title, yellow)
            text(x, 190, 'clearValue', '--' if sleep else value)
        text(130, 215, 'clearValue', '99999' if edge else '12840')
        if edge:
            text(89, 215, 'icons', 'A', yellow, 'right')
            text(171, 215, 'icons', 'D', yellow, 'left')
        d.rectangle((113, 240, 146, 248), outline=yellow)
        d.rectangle((147, 242, 148, 246), yellow)
        d.rectangle((115, 242, 136, 246), yellow)
        for y in range(260):
            for x in range(260):
                if screen.getpixel((x, y)) != (0, 0, 0):
                    assert (x-129.5)**2 + (y-129.5)**2 <= 122**2, (x, y)
    mask = Image.new('L', screen.size)
    ImageDraw.Draw(mask).ellipse((0, 0, 259, 259), fill=255)
    screen.putalpha(mask)
    return screen


if __name__ == '__main__':
    for path in ROOT.glob('resources*/**/*.xml'):
        ET.parse(path)
    for font in ('clearText', 'clearValue', 'clearLabel'):
        for char, (mask, advance, offset, _) in load(font).items():
            assert set(mask.tobytes()) <= {0, 255}
            assert 0 <= offset <= advance - mask.width
        assert all(c in load(font) for c in '0123456789-:ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    for node in ET.parse(ROOT / 'resources/strings/strings.xml').getroot():
        if node.get('id').startswith('WEATHER_'):
            assert measure('clearLabel', node.text) <= 196
    assert measure('clearValue', '99999') == 75
    assert measure('clearText', '23:59') <= 54
    props = {node.get('id'): node.text for node in ET.parse(ROOT / 'resources/settings/properties.xml').getroot()}
    for node in ET.parse(ROOT / 'resources/settings/settings.xml').getroot():
        key = node.get('propertyKey').split('.')[-1]
        choices = [entry.get('value') for entry in node.iter('listEntry')]
        if choices:
            assert props[key] in choices, (key, props[key])
    for font in ('clearText', 'clearValue'):
        zero = load(font)['0'][0]
        assert zero.getpixel((zero.width // 2, zero.height // 2)) == 0
    assert [props[k+'ValueShows'] for k in ('left', 'middle', 'right')] == ['10', '14', '13']
    assert props['bottomFieldShows'] == '17'
    assert props['showClockBg'] == props['showDataBg'] == 'false'
    layouts = [(3, 3, 3), (3, 4, 3), (3, 3, 4), (4, 3, 3), (4, 3, 4),
               (3, 4, 4), (4, 4, 3), (4, 4, 4), (3, 3, 3, 3), (3, 3, 3, 4),
               (4, 3, 3, 3), (4, 4), (5, 3, 3)]
    for layout in layouts:
        used = 0
        for count in layout:
            left = 174 * used // sum(layout)
            used += count
            right = 174 * used // sum(layout)
            assert any(measure(f, '8' * count) <= right - left - 4
                       for f in ('clearValue', 'clearText', 'clearLabel'))
        assert right == 174
    render(edge=True)
    render(sleep=True)
    render(old=True).save(ROOT / 'docs/upstream.png')
    render().save(ROOT / 'docs/clear.png')
    print('PASS: glyphs, weather, circle, three-digit fields, five-digit steps and sleep')
