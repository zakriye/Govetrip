"""Remap the purple/pink palette to GoVeTrip navy + coral. Usage: retheme.py [--apply] files..."""
import colorsys
import re
import sys

NAVY_H = 217 / 360.0
CORAL_H = 11 / 360.0


def remap(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    deg = h * 360
    if s < 0.1:
        return None
    if 250 <= deg < 318:
        nh, ns = NAVY_H, min(s, 0.62)
    elif 318 <= deg <= 350 or deg < 6:
        nh, ns = CORAL_H, s
        if l < 0.3:
            ns = min(s, 0.55)
    else:
        return None
    nr, ng, nb = colorsys.hls_to_rgb(nh, l, ns)
    return round(nr * 255), round(ng * 255), round(nb * 255)


HEX = re.compile(r'#([0-9a-fA-F]{6})\b')
HEX3 = re.compile(r'#([0-9a-fA-F]{3})\b(?![0-9a-fA-F])')
RGB = re.compile(r'rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})')


def conv_hex(m):
    v = m.group(1)
    r, g, b = int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)
    out = remap(r, g, b)
    return m.group(0) if out is None else '#%02x%02x%02x' % out


def conv_hex3(m):
    v = m.group(1)
    r, g, b = [int(c * 2, 16) for c in v]
    out = remap(r, g, b)
    return m.group(0) if out is None else '#%02x%02x%02x' % out


def conv_rgb(m):
    r, g, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
    out = remap(r, g, b)
    if out is None:
        return m.group(0)
    return m.group(0)[:m.group(0).index('(') + 1] + '%d,%d,%d' % out


def process(text):
    text, n1 = HEX.subn(conv_hex, text)
    text, n2 = RGB.subn(conv_rgb, text)
    return text


def main():
    apply = '--apply' in sys.argv
    for path in [a for a in sys.argv[1:] if not a.startswith('--')]:
        with open(path, encoding='utf-8', newline='') as f:
            old = f.read()
        new = process(old)
        changed = sum(1 for a, b in zip(HEX.findall(old) + [m for m in RGB.findall(old)], HEX.findall(new) + [m for m in RGB.findall(new)]) if a != b)
        print(path, 'changed' if new != old else 'same', changed)
        if apply and new != old:
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(new)


if __name__ == '__main__':
    main()
