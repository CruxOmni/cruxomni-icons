"""Builds every CruxOmni and CruxMail logo file from shapes.py and brand/themes.v1.json.
Run: pip install cairosvg pillow && python3 source/build.py"""
import io, json, os, shutil, sys
from pathlib import Path
import cairosvg
from PIL import Image
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import shapes as s

REPO = Path(__file__).resolve().parent.parent
BRANDS = {'cruxomni': ('CruxOmni', 'Omni'), 'cruxmail': ('CruxMail', 'Mail')}
ID, NAME, SECOND, ROOT = 'cruxomni', 'CruxOmni', 'Omni', REPO / 'cruxomni'
T = json.loads((REPO / 'brand/themes.v1.json').read_text())['themes']
KINDS = {k: (v['ink'], v['accent']) for k, v in T.items()}
KINDS['mono'] = ('currentColor',) * 2
KINDS['white'] = ('#FFFFFF',) * 2
n = s.n

def emblem_paths(cx, cy, h, small=False):
    top, left, right = s.emblem(k=h / 1200, dx=cx, dy=cy, **(dict(gap=96) if small else {}))
    return top, left + right

# Sizes shared by the CruxOmni Group brands: letters 175 high (x-height), emblem 445 wide, gap 81, sheet 740 high.
XH, EW, GAP, SHEET, SIDE = 175, 445, 81, 740, 89

def art(asset):
    """(width, height, ink path, accent path)"""
    if asset in ('emblem', 'emblem-small'):
        a, b = emblem_paths(640, 640, 1200, asset == 'emblem-small')
        return 1280, 1280, a, b
    k = XH / 600
    if asset == 'wordmark':
        x, y = 24, 24 + (s.CY + s.R) * k
        a, b, w = s.wordmark(k, x, y, SECOND)
        return round(w + 48, 2), round(2 * s.R * k + 48, 2), a, b
    ea, eb = emblem_paths(SIDE + EW / 2, SHEET / 2, EW * 1200 / (2 * s.H))
    a, b, w = s.wordmark(k, SIDE + EW + GAP, SHEET / 2 + s.CY * k, SECOND)
    return round(SIDE + EW + GAP + w + SIDE, 2), SHEET, ea + a, eb + b

def svg(asset, kind):
    w, h, a, b = art(asset); ink, acc = KINDS[kind]
    body = f'<path fill="{ink}" d="{a}"/><path fill="{acc}" d="{b}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" role="img" aria-label="{NAME}"><title>{NAME}</title>{body}</svg>\n'

def tile(asset, kind, W, H, share, bg=None, radius=0):
    """asset centred on a W x H sheet; share = part of the sheet it fills (its own artwork, not its padding)"""
    w, h, a, b = art(asset); ink, acc = KINDS[kind]
    pad = {'emblem': 40, 'emblem-small': 40}.get(asset, 0)
    if asset == 'logo': iw, ih = w - 2 * SIDE, EW * 1200 / (2 * s.H)
    else: iw, ih = w - 2 * pad, h - 2 * pad
    k = min(W * share / iw, H * share / ih)
    r = f'<rect width="{W}" height="{H}" rx="{radius}" fill="{bg}"/>' if bg else ''
    if bg and radius * 2 >= W: r = f'<circle cx="{W/2}" cy="{H/2}" r="{W/2}" fill="{bg}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{r}<g transform="translate({W/2 - w*k/2:.3f} {H/2 - h*k/2:.3f}) scale({k:.6f})">'
            f'<path fill="{ink}" d="{a}"/><path fill="{acc}" d="{b}"/></g></svg>')

def png(src, w, out=None, opaque=False):
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=src.encode(), output_width=w)))
    if opaque: im = im.convert('RGB')
    if out:
        p = ROOT / out; p.parent.mkdir(parents=True, exist_ok=True); im.save(p, optimize=True)
    return im

def write(path, text):
    p = ROOT / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)

def vector(paths, vw, vh, tx, ty, k, dw=108, dh=108):
    """Android vector drawable; paths = [(colour, d)]"""
    ps = '\n'.join(f'        <path android:fillColor="{c}" android:pathData="{d}"/>' for c, d in paths)
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<vector xmlns:android="http://schemas.android.com/apk/res/android"\n    android:width="{n(dw)}dp"\n    android:height="{n(dh)}dp"\n'
            f'    android:viewportWidth="{n(vw)}"\n    android:viewportHeight="{n(vh)}">\n    <group android:translateX="{n(tx)}" android:translateY="{n(ty)}" android:scaleX="{k:.5f}" android:scaleY="{k:.5f}">\n{ps}\n    </group>\n</vector>\n')

def main(ident):
    global ID, NAME, SECOND, ROOT
    ID, (NAME, SECOND), ROOT = ident, BRANDS[ident], REPO / ident
    shutil.rmtree(ROOT, ignore_errors=True)
    for asset in ('logo', 'emblem', 'emblem-small', 'wordmark'):
        for kind in KINDS: write(f'svg/{ID}-{asset}-{kind}.svg', svg(asset, kind))
    # website
    w, h, a, b = art('emblem-small'); L, D = KINDS['light'], KINDS['dark']
    write('web/favicon.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><style>.i{{fill:{L[0]}}}.a{{fill:{L[1]}}}@media (prefers-color-scheme:dark){{.i{{fill:{D[0]}}}.a{{fill:{D[1]}}}}}</style><path class="i" d="{a}"/><path class="a" d="{b}"/></svg>\n')
    png(tile('emblem', 'light', 32, 32, .96), 32, 'web/favicon-32.png')
    ico = [png(tile('emblem-small' if z < 32 else 'emblem', 'light', z, z, .98), z).convert('RGBA') for z in (16, 24, 32, 48)]
    ico[-1].save(ROOT / 'web/favicon.ico', sizes=[(i.width, i.height) for i in ico], append_images=ico[:-1])
    white, night = '#FFFFFF', T['dark']['backgrounds'][0]
    png(tile('emblem', 'light', 180, 180, .62, white), 180, 'web/apple-touch-icon-180.png', True)
    for z in (192, 512): png(tile('emblem', 'light', z, z, .72, white), z, f'web/pwa-{z}.png', True)
    png(tile('emblem', 'light', 512, 512, .52, white), 512, 'web/pwa-maskable-512.png', True)
    for kind, bg in (('light', white), ('dark', night)):
        png(tile('logo', kind, 1200, 630, .62, bg), 1200, f'web/share-1200x630-{kind}.png', True)
        png(tile('emblem', kind, 1024, 1024, .58, bg), 1024, f'social/profile-1024-{kind}.png', True)
        for asset, wd in (('logo', 200), ('wordmark', 160)):
            for m, x in ((1, ''), (2, '@2x')): png(svg(asset, kind), wd * m, f'email/{asset}-{kind}{x}.png')
    # large pictures and print
    for kind in ('light', 'dark', 'white'): png(svg('logo', kind), 2400, f'print/{ID}-logo-{kind}-2400.png')
    for asset in ('logo', 'emblem', 'wordmark'):
        for kind in ('light', 'dark', 'mono'):
            src = svg(asset, kind).replace('currentColor', '#000000')
            cairosvg.svg2pdf(bytestring=src.encode(), write_to=str(ROOT / f'print/{ID}-{asset}-{kind}.pdf'))
    # Android
    res = 'android/res/'
    for asset in ('logo', 'emblem', 'wordmark'):
        for kind, folder in (('light', 'drawable'), ('dark', 'drawable-night')):
            w, h, a, b = art(asset); c = KINDS[kind]
            write(f'{res}{folder}/{ID}_{asset}.xml', vector([(c[0], a), (c[1], b)], w, h, 0, 0, 1, 24 * w / h, 24))
    w, h, a, b = art('emblem'); k = 56 / 1200; t = 54 - 640 * k
    for kind, folder in (('light', 'drawable'), ('dark', 'drawable-night')):
        c = KINDS[kind]; write(f'{res}{folder}/ic_launcher_foreground.xml', vector([(c[0], a), (c[1], b)], 108, 108, t, t, k))
    write(f'{res}drawable/ic_launcher_monochrome.xml', vector([('#FF000000', a + b)], 108, 108, t, t, k))
    for folder, c in (('values', white), ('values-night', night)):
        write(f'{res}{folder}/ic_launcher_background.xml', f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{c}</color>\n</resources>\n')
    adaptive = ('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n    <background android:drawable="@color/ic_launcher_background"/>\n'
                '    <foreground android:drawable="@drawable/ic_launcher_foreground"/>\n    <monochrome android:drawable="@drawable/ic_launcher_monochrome"/>\n</adaptive-icon>\n')
    for f in ('ic_launcher', 'ic_launcher_round'): write(f'{res}mipmap-anydpi-v26/{f}.xml', adaptive)
    for dens, z in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
        png(tile('emblem', 'light', z, z, .66, white, z * .2), z, f'{res}mipmap-{dens}/ic_launcher.png')
        png(tile('emblem', 'light', z, z, .6, white, z / 2), z, f'{res}mipmap-{dens}/ic_launcher_round.png')
    png(tile('emblem', 'light', 512, 512, .62, white), 512, 'android/play-store-512.png', True)
    # iOS
    cat = f'ios/{NAME}.xcassets/'; info = {'author': 'xcode', 'version': 1}
    write(cat + 'Contents.json', json.dumps({'info': info}, indent=2) + '\n')
    app = cat + 'AppIcon.appiconset/'
    png(tile('emblem', 'light', 1024, 1024, .62, white), 1024, app + 'icon-light.png', True)
    png(tile('emblem', 'dark', 1024, 1024, .62), 1024, app + 'icon-dark.png')
    png(tile('emblem', 'white', 1024, 1024, .62, '#000000'), 1024).convert('L').save(ROOT / (app + 'icon-tinted.png'), optimize=True)
    base = {'idiom': 'universal', 'platform': 'ios', 'size': '1024x1024'}
    lum = lambda v: {'appearances': [{'appearance': 'luminosity', 'value': v}]}
    write(app + 'Contents.json', json.dumps({'images': [{'filename': 'icon-light.png', **base}, {**lum('dark'), 'filename': 'icon-dark.png', **base}, {**lum('tinted'), 'filename': 'icon-tinted.png', **base}], 'info': info}, indent=2) + '\n')
    for asset in ('logo', 'emblem', 'wordmark'):
        d = f'{cat}{ID}-{asset}.imageset/'
        for kind in ('light', 'dark'): write(f'{d}{asset}-{kind}.svg', svg(asset, kind))
        write(d + 'Contents.json', json.dumps({'images': [{'filename': f'{asset}-light.svg', 'idiom': 'universal'}, {**lum('dark'), 'filename': f'{asset}-dark.svg', 'idiom': 'universal'}], 'info': info, 'properties': {'preserves-vector-representation': True}}, indent=2) + '\n')

def rgb(h): return {c: f'0x{h[i:i + 2]}' for c, i in (('red', 1), ('green', 3), ('blue', 5))}

def mail_app():
    """What only a mail app needs: alerts, opening screens, small pictures in emails, and the logo beside the sender's name"""
    white, night = '#FFFFFF', T['dark']['backgrounds'][0]
    # alerts: one flat shape, the phone or browser gives it its colour
    png(tile('emblem-small', 'white', 96, 96, .84), 96, 'web/notification-badge-96.png')
    png(tile('emblem', 'white', 512, 512, .72), 512, 'web/pwa-monochrome-512.png')
    w, h, a, b = art('emblem-small'); k = 20 / 1200; t = 12 - 640 * k
    write('android/res/drawable/ic_notification.xml', vector([('#FFFFFFFF', a + b)], 24, 24, t, t, k, 24, 24))
    # opening screens
    w, h, a, b = art('emblem'); k = 160 / 1200; t = 144 - 640 * k
    for kind, folder, colour in (('light', '', white), ('dark', '-night', night)):
        c = KINDS[kind]
        write(f'android/res/drawable{folder}/ic_splash.xml', vector([(c[0], a), (c[1], b)], 288, 288, t, t, k, 288, 288))
        write(f'android/res/values{folder}/splash_background.xml', f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="splash_background">{colour}</color>\n</resources>\n')
    cat = f'ios/{NAME}.xcassets/'; info = {'author': 'xcode', 'version': 1}
    colour = lambda h: {'color-space': 'srgb', 'components': {'alpha': '1.000', **rgb(h)}}
    write(cat + 'LaunchBackground.colorset/Contents.json', json.dumps({'colors': [{'color': colour(white), 'idiom': 'universal'}, {'appearances': [{'appearance': 'luminosity', 'value': 'dark'}], 'color': colour(night), 'idiom': 'universal'}], 'info': info}, indent=2) + '\n')
    write(f'{cat}{ID}-emblem-mono.imageset/emblem-mono.svg', svg('emblem', 'mono').replace('currentColor', '#000000'))
    write(f'{cat}{ID}-emblem-mono.imageset/Contents.json', json.dumps({'images': [{'filename': 'emblem-mono.svg', 'idiom': 'universal'}], 'info': info, 'properties': {'preserves-vector-representation': True, 'template-rendering-intent': 'template'}}, indent=2) + '\n')
    # inside emails, and the picture mail services show beside the sender's name (BIMI)
    for kind in ('light', 'dark'):
        for m, x in ((1, ''), (2, '@2x')): png(tile('emblem', kind, 48, 48, .96), 48 * m, f'email/emblem-{kind}{x}.png')
    ink, acc = KINDS['light']
    top, rest = emblem_paths(256, 256, 317)
    write('email/sender-logo.svg', f'<svg xmlns="http://www.w3.org/2000/svg" version="1.2" baseProfile="tiny-ps" viewBox="0 0 512 512"><title>{NAME}</title><rect width="512" height="512" fill="{white}"/><path fill="{ink}" d="{top}"/><path fill="{acc}" d="{rest}"/></svg>\n')

if __name__ == '__main__':
    for ident in BRANDS:
        main(ident)
        if ident == 'cruxmail': mail_app()
        print(ident, sum(p.is_file() for p in ROOT.rglob('*')), 'files')
