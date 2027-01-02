"""Photos v2 : le rendu « photo de luxe » de ce matin (flacon GHK sur fond noir généré dans ElevenLabs,
flux « Novalyx - packshots fond noir »), récupéré dans docs/photos-fond-noir/.
On efface l'ancienne étiquette en gardant la lumière, on pose la nouvelle étiquette fine,
poudre bleu roi pour GHK-Cu, GLOW, KLOW, puis flacon seul + kit de 10.
Usage : python3 scripts/photos-v2.py [dossier_sortie]
"""
import importlib.util, math, os, sys
import numpy as np, cv2
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("pfn", os.path.join(ROOT, "scripts/photos-fond-noir.py"))
pfn = importlib.util.module_from_spec(spec)
sys.argv_backup = sys.argv
spec.loader.exec_module(pfn)

SRC = os.path.join(ROOT, "docs/photos-fond-noir/recupere-elevenlabs-ghk-fond-noir-ce-matin.png")
_args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = _args[0] if _args else os.path.join(ROOT, "public/products")

# géométrie du flacon dans l'image recadrée 1024 x 1024
CX, R, TOP, H, CURVE = 514.0, 154.0, 452, 258, 5
POWDER = (722, 870, 356, 672)   # y0, y1, x0, x1


def load_base():
    im = Image.open(SRC).convert("RGB").crop((302, 0, 1070, 768)).resize((1024, 1024), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    # efface l'ancienne étiquette : on garde seulement la lumière de chaque colonne,
    # et on repeint en prune (couleur du site), avec un grain léger
    x0, x1 = int(CX - R) + 1, int(CX + R) - 1
    tops = {}
    prof = {}
    for x in range(x0, x1):
        t = TOP + CURVE * math.cos(math.asin(max(-0.999, min(0.999, (x - CX) / R))))
        tops[x] = t
        col = a[int(t) + 5:int(t + H), x].mean(1)
        prof[x] = np.percentile(col, 30)
    ref = np.median([prof[x] for x in range(int(CX - 40), int(CX + 40))])
    plum = np.array([36, 12, 24], np.float32)
    rng = np.random.default_rng(3)
    for x in range(x0, x1):
        t = tops[x]
        y0, y1 = int(t) + 5, int(t + H)
        f = float(np.clip(prof[x] / ref, 0.45, 1.8))
        a[y0:y1, x] = plum * f + rng.normal(0, 1.4, (y1 - y0, 1))
    # bouchon plus foncé : bordeaux profond (pixels rouge/magenta du haut du flacon)
    top = a[150:300]
    red = np.clip((top[..., 0] - top[..., 1] - 25) / 30, 0, 1)[..., None]
    deep = top * np.array([0.62, 0.55, 0.62], np.float32)
    a[150:300] = top * (1 - red) + deep * red
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def blue_powder(img, k=1.0):
    a = np.asarray(img).astype(np.float32) / 255.0
    lum = a.mean(2)
    y0, y1, x0, x1 = POWDER
    m = np.zeros_like(lum)
    m[y0:y1, x0:x1] = 1
    m *= np.clip((lum - 0.05) / 0.12, 0, 1)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    blue = np.array([0.09, 0.14, 0.62], np.float32)
    tint = np.clip(blue * k * (0.10 + 0.78 * lum[..., None] ** 1.4) + 0.03 * k * lum[..., None] ** 8, 0, 1)
    return Image.fromarray((np.clip(a * (1 - m) + tint * m, 0, 1) * 255).astype(np.uint8))


def art_for(name, dose, kind, lot):
    art = pfn.label_art(name, dose, kind, lot)                # dessinée pour R = 176.5
    k = R / pfn.R
    art = art.resize((int(art.width * k), int(art.height * k)), Image.LANCZOS)
    canvas = Image.new("RGBA", (art.width, H * pfn.S), (0, 0, 0, 0))
    canvas.alpha_composite(art, (0, int(4 * pfn.S)))
    return canvas


def main():
    base = load_base()
    # la fonction wrap du premier script lit ces valeurs
    pfn.CX, pfn.R, pfn.TOP, pfn.H, pfn.CURVE = CX, R, TOP, H, CURVE
    pfn.FW = int(math.pi * R)
    os.makedirs(os.path.join(OUT, "kit"), exist_ok=True)
    for pid, d, name, dose, kind, lot in pfn.PRODUCTS:
        R0 = R
        pfn.R = 176.5
        art = art_for(name, dose, kind, lot)
        pfn.R = R0
        b = blue_powder(base) if pid in pfn.BLUE else base
        single = pfn.wrap(b, art)
        big = single.resize((1200, 1200), Image.LANCZOS)
        big.save(os.path.join(OUT, f"{pid}-{d}.jpg"), quality=90, optimize=True, progressive=True)
        print("ok", pid, d)


if __name__ == "__main__" and "--kits" not in sys.argv:
    main()


# ─── kits : 5 + 5 superposés, et 10 en ligne ───────────────────────────────
from PIL import ImageChops, ImageDraw

CROP = (340, 178, 690, 880)          # flacon dans l'image 1024
WIDTHS = [(200, 368, 660), (340, 368, 661), (350, 405, 632), (415, 413, 607), (430, 369, 659),
          (450, 361, 668), (840, 361, 667), (870, 368, 661), (878, 372, 658)]


def silhouette():
    m = Image.new("L", (1024, 1024), 0)
    d = ImageDraw.Draw(m)
    pts_l = [(x0, y) for y, x0, x1 in WIDTHS]
    pts_r = [(x1, y) for y, x0, x1 in reversed(WIDTHS)]
    d.polygon(pts_l + pts_r, fill=255)
    d.rounded_rectangle([366, 192, 662, 250], 18, fill=255)
    return m.filter(ImageFilter.GaussianBlur(1.2))


def opaque(single):
    o = np.zeros((1024, 1024), np.uint8)
    for x in range(int(CX - R) + 2, int(CX + R) - 2):
        t = TOP + CURVE * math.cos(math.asin(max(-0.999, min(0.999, (x - CX) / R))))
        o[int(t) + 1:int(t + H) - 1, x] = 255
    lum = np.asarray(single.convert("L"))
    cap = np.zeros_like(o)
    cap[180:345] = np.where(lum[180:345] > 18, 255, 0)
    cap = cv2.morphologyEx(cap, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    return Image.fromarray(np.maximum(o, cap)).filter(ImageFilter.GaussianBlur(1.0))


def backdrop(W, Hh):
    yy, xx = np.mgrid[0:Hh, 0:W].astype(np.float32)
    xx /= W; yy /= Hh
    spot = np.exp(-(((xx - 0.5) / 0.38) ** 2 + ((yy - 0.42) / 0.34) ** 2))
    bg = np.array([14, 5, 9], np.float32) + spot[..., None] * np.array([22, 7, 14], np.float32)
    return Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))


def place_row(canvas, v, mk, op, centers, y, reflect=True, blur=0, dim=1.0):
    w, h = v.size
    if blur:
        v = v.filter(ImageFilter.GaussianBlur(blur))
    if dim < 1:
        v = Image.blend(Image.new("RGB", v.size, (0, 0, 0)), v, dim)
    body = int(h * 0.985)
    for cx in centers:
        box = (int(cx - w / 2), int(y))
        if reflect:
            ref = v.crop((0, int(body * 0.62), w, body)).transpose(Image.FLIP_TOP_BOTTOM)
            fade = Image.linear_gradient("L").resize(ref.size).point(lambda t: int((255 - t) * 0.22))
            rm = ImageChops.multiply(fade, mk.crop((0, int(body * 0.62), w, body)).transpose(Image.FLIP_TOP_BOTTOM))
            canvas.paste(ref.filter(ImageFilter.GaussianBlur(1.5)), (box[0], box[1] + body), rm)
        under = canvas.crop((box[0], box[1], box[0] + w, box[1] + h))
        canvas.paste(ImageChops.lighter(under, v), box, mk)
        canvas.paste(v, box, op)


def grain(img, s=2.0):
    a = np.asarray(img).astype(np.float32)
    a += np.random.default_rng(11).normal(0, s, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def kits(single, sil, opq):
    from PIL import ImageEnhance
    lit = ImageEnhance.Contrast(ImageEnhance.Brightness(single).enhance(1.12)).enhance(1.10)
    v0, m0, o0 = lit.crop(CROP), sil.crop(CROP), opq.crop(CROP)
    def scaled(k):
        sz = (int(v0.width * k), int(v0.height * k))
        return v0.resize(sz, Image.LANCZOS), m0.resize(sz, Image.LANCZOS), o0.resize(sz, Image.LANCZOS)
    # 5 + 5 (carré 1200) : fond noir du site, flacons grands, rangée du haut entière juste au-dessus
    c = Image.new("RGB", (1200, 1200), (14, 5, 9))
    step = 1130 / 5
    cs = [35 + step * (i + 0.5) for i in range(5)]
    v, m, o = scaled(0.60)
    place_row(c, v, m, o, cs, 150, reflect=True, blur=0.5, dim=0.94)
    v, m, o = scaled(0.62)
    place_row(c, v, m, o, cs, 590)
    k55 = grain(c)
    # 10 en ligne (bandeau 2400 x 1000)
    c = backdrop(2400, 1000)
    step = 2240 / 10
    cs = [80 + step * (i + 0.5) for i in range(10)]
    v, m, o = scaled(0.62)
    place_row(c, v, m, o, cs, 300)
    k10 = grain(c)
    return k55, k10


def main_kits():
    base = load_base()
    pfn.CX, pfn.R, pfn.TOP, pfn.H, pfn.CURVE = CX, R, TOP, H, CURVE
    pfn.FW = int(math.pi * R)
    sil = silhouette()
    for sub in ("kit", "kit10", "w480", "w1200", "w480/kit", "w1200/kit"):
        os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    for pid, d, name, dose, kind, lot in pfn.PRODUCTS:
        pfn.R = 176.5
        art = art_for(name, dose, kind, lot)
        pfn.R = R
        b = blue_powder(base) if pid in pfn.BLUE else base
        single = pfn.wrap(b, art)
        opq = opaque(single)
        k55, k10 = kits(single, sil, opq)
        # flacon seul : bleu plus profond que dans les kits (les kits sont éclaircis pour l'effet de groupe)
        if pid in pfn.BLUE:
            single = pfn.wrap(blue_powder(base, 0.62), art)
        big = single.resize((1200, 1200), Image.LANCZOS)
        big.save(os.path.join(OUT, f"{pid}-{d}.jpg"), quality=90, optimize=True, progressive=True)
        k55.save(os.path.join(OUT, "kit", f"{pid}-{d}.jpg"), quality=88, optimize=True, progressive=True)
        k10.save(os.path.join(OUT, "kit10", f"{pid}-{d}.jpg"), quality=88, optimize=True, progressive=True)
        for w in (480, 1200):
            big.resize((w, w), Image.LANCZOS).save(os.path.join(OUT, f"w{w}", f"{pid}-{d}.webp"), quality=82, method=6)
            k55.resize((w, w), Image.LANCZOS).save(os.path.join(OUT, f"w{w}", "kit", f"{pid}-{d}.webp"), quality=82, method=6)
        print("ok", pid, d)


if __name__ == "__main__" and "--kits" in sys.argv:
    main_kits()
