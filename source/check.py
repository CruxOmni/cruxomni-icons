"""Checks the logo files. Run: python3 source/check.py"""
import io, json, re, sys
from pathlib import Path
from PIL import Image
import cairosvg
import xml.dom.minidom as dom
REPO = Path(__file__).resolve().parent.parent
T = json.loads((REPO / 'brand/themes.v1.json').read_text())['themes']; bad = []; done = 0
def ok(c, m):
    global done; done += 1
    if not c: bad.append(m)
def lum(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def ratio(a, b): a, b = sorted((lum(a), lum(b)), reverse=True); return (a + .05) / (b + .05)
for name, t in T.items():
    need = 7 if name.startswith('contrast') else 3
    for bg in t['backgrounds']:
        for part in ('ink', 'accent'): ok(ratio(t[part], bg) >= need, f'{name} {part} on {bg} is below {need}:1')
for ident, name in (('cruxomni', 'CruxOmni'), ('cruxmail', 'CruxMail')):
    ROOT = REPO / ident
    for asset in ('logo', 'emblem', 'emblem-small', 'wordmark'):
        shapes = set()
        for kind in [*T, 'mono', 'white']:
            x = (ROOT / f'svg/{ident}-{asset}-{kind}.svg').read_text()
            ok(not re.search(r'<(text|image|script|style|use|font)|href|url\(', x), f'{ident} {asset}-{kind} holds something that is not a shape')
            ok(len(x) < 12000, f'{ident} {asset}-{kind} is too heavy'); shapes.add(tuple(re.findall(r' d="([^"]+)"', x)))
            if kind in T: ok(set(re.findall(r'fill="([^"]+)"', x)) == {T[kind]['ink'], T[kind]['accent']}, f'{ident} {asset}-{kind} has the wrong colours')
        ok(len(shapes) == 1, f'{ident} {asset} is not the same shape in every kind')
    # the three pieces of the small emblem stay apart at 16 px
    im = Image.open(io.BytesIO(cairosvg.svg2png(url=str(ROOT / f'svg/{ident}-emblem-small-mono.svg'), output_width=16))).split()[-1]
    row = [im.getpixel((x, 10)) for x in range(16)]; ok(min(row[4:9]) < 140, 'the gap closes at 16 px')
    sizes = {'web/favicon-32.png': (32, 32), 'web/apple-touch-icon-180.png': (180, 180), 'web/pwa-192.png': (192, 192), 'web/pwa-512.png': (512, 512), 'web/pwa-maskable-512.png': (512, 512),
             'web/share-1200x630-light.png': (1200, 630), 'web/share-1200x630-dark.png': (1200, 630), 'social/profile-1024-light.png': (1024, 1024), 'social/profile-1024-dark.png': (1024, 1024), 'android/play-store-512.png': (512, 512)}
    for f, z in sizes.items(): ok(Image.open(ROOT / f).size == z, f'{f} has the wrong size')
    ok(set(Image.open(ROOT / 'web/favicon.ico').info['sizes']) == {(16, 16), (24, 24), (32, 32), (48, 48)}, 'favicon.ico sizes')
    for f in ('light',): ok(Image.open(ROOT / f'ios/{name}.xcassets/AppIcon.appiconset/icon-{f}.png').mode == 'RGB', 'iOS icon must not be see-through')
    for p in [*ROOT.glob('android/res/**/*.xml'), *ROOT.glob('**/*.svg')]:
        try: dom.parse(str(p)); ok(True, '')
        except Exception as e: ok(False, f'{p.name}: {e}')
    for p in ROOT.glob('ios/**/Contents.json'):
        for i in json.loads(p.read_text()).get('images', []): ok((p.parent / i['filename']).exists(), f'{p.parent.name}: missing {i["filename"]}')
a, b = [[re.findall(r' d="([^"]+)"', (REPO / f'{k}/svg/{k}-emblem-light.svg').read_text())] for k in ('cruxomni', 'cruxmail')]
ok(a == b, 'both brands must share one emblem')
print(f'{done - len(bad)} of {done} checks passed'); [print('FAIL', b) for b in bad]; sys.exit(bool(bad))
