import colorsys, re, sys

def hue(h):
    r, g, b = int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)
    return colorsys.rgb_to_hls(r / 255, g / 255, b / 255)[0] * 360

GRAD = re.compile(r'linear-gradient\(([^;{}]*?)\)')
CORAL_DARK = '#d6402a'

def fix(m):
    body = m.group(0)
    hexes = re.findall(r'#[0-9a-fA-F]{6}\b', body)
    if len(hexes) < 2:
        return body
    hs = [hue(x) for x in hexes]
    coral = [i for i, v in enumerate(hs) if v < 25 or v > 345]
    blue = [i for i, v in enumerate(hs) if 200 <= v <= 250]
    if coral and blue:
        for i in blue:
            body = body.replace(hexes[i], CORAL_DARK, 1)
        return body
    return body

for p in sys.argv[1:]:
    s = open(p, encoding='utf-8', newline='').read()
    n = GRAD.sub(fix, s)
    print(p, 'changed' if n != s else 'same')
    open(p, 'w', encoding='utf-8', newline='').write(n)
