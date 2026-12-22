"""Turn the chosen illustrations and photos in raw/ into web images in web/ (WebP, two widths each).

Run after adding or replacing an illustration:  python site-src/images/make.py
The build copies web/ to site/img/.
Photos (R-*) are AI-generated stand-ins until the real shoot; every candidate from both tools is kept in raw-photo/.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
RAW, WEB = HERE / 'raw', HERE / 'web'
WIDE_PHOTOS = {'R-office', 'R-team', 'R-recruit'}   # page-lead photos
LIFE = ['survey', 'construction', 'landscape', 'products', 'insurance']   # stage order, for the collage


def widths(name):
    return (1600, 800) if name.startswith(('L-', 'R-lead-')) or name in WIDE_PHOTOS else (1000, 560)


def save(im, name):
    for w in widths(name):
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(WEB / f'{name}-{w}.webp', 'WEBP', quality=82, method=6)


def subject(im, pad=30):
    """Crop to the drawing itself, ignoring the faint background grid."""
    g = im.convert('L').point(lambda v: 255 if v < 200 else 0)
    l, t, r, b = g.getbbox()
    return im.crop((max(l - pad, 0), max(t - pad, 0), min(r + pad, im.width), min(b + pad, im.height)))


def collage():
    """All five service leads in one row, in life order, on white (service list page, 21:8 frame)."""
    W, H, gap = 2100, 800, 40
    tiles = [subject(Image.open(RAW / f'shirakawa-L-{k}.png').convert('RGB')) for k in LIFE]
    h = 560
    tiles = [t.resize((round(t.width * h / t.height), h), Image.LANCZOS) for t in tiles]
    total = sum(t.width for t in tiles) + gap * (len(tiles) - 1)
    if total > W - 2 * gap:                       # shrink all alike to fit
        k = (W - 2 * gap - gap * (len(tiles) - 1)) / sum(t.width for t in tiles)
        tiles = [t.resize((round(t.width * k), round(t.height * k)), Image.LANCZOS) for t in tiles]
        total = sum(t.width for t in tiles) + gap * (len(tiles) - 1)
    sheet = Image.new('RGB', (W, H), (255, 255, 255))
    x = (W - total) // 2
    for t in tiles:
        mask = Image.new('L', t.size, 255)        # fade the tile's edges into the white sheet
        f = 28
        for i in range(f):
            v = round(255 * i / f)
            for box in [(i, i, t.width - i, i + 1), (i, t.height - i - 1, t.width - i, t.height - i),
                        (i, i, i + 1, t.height - i), (t.width - i - 1, i, t.width - i, t.height - i)]:
                mask.paste(v, box)
        sheet.paste(t, (x, (H - t.height) // 2), mask)
        x += t.width + gap
    return sheet


def photo_strip():
    """The five service lead photos as tall slices side by side, in life order (service list page, 21:8 frame)."""
    W, H, gap = 2100, 800, 12
    w = (W - gap * (len(LIFE) - 1)) // len(LIFE)
    sheet = Image.new('RGB', (W, H), (255, 255, 255))
    for i, k in enumerate(LIFE):
        im = Image.open(RAW / f'shirakawa-R-lead-{k}.png').convert('RGB')
        s = H / im.height
        im = im.resize((round(im.width * s), H), Image.LANCZOS)
        x0 = max(0, min(im.width - w, round(im.width * 0.42) - w // 2))   # subjects sit a little left of centre
        sheet.paste(im.crop((x0, 0, x0 + w, H)), (i * (w + gap), 0))
    return sheet


def main():
    WEB.mkdir(exist_ok=True)
    for old in WEB.glob('*.webp'):
        old.unlink()
    n = 0
    for f in sorted(RAW.glob('shirakawa-*.png')):
        if f.stem.endswith('-gemini'):      # comparison runs, not used
            continue
        save(Image.open(f).convert('RGB'), f.stem.removeprefix('shirakawa-'))
        n += 1
    save(collage(), 'L-all')
    if all((RAW / f'shirakawa-R-lead-{k}.png').exists() for k in LIFE):
        save(photo_strip(), 'R-lead-all')
    print(f'{n + 1} images -> {WEB}')


if __name__ == '__main__':
    main()
