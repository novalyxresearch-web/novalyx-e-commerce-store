"""Photos produit sur fond noir (thème foncé).
Part du flacon de base (docs/photos-fond-noir/base-flacon-etiquette-vierge.png, étiquette vierge,
fait avec ElevenLabs), écrit l'étiquette de chaque produit en Poppins, la courbe sur le flacon,
puis compose la photo « kit de 10 flacons ».
Usage : python3 scripts/photos-fond-noir.py [dossier_sortie]   (par défaut public/products)
"""
import math, os, sys
import numpy as np, cv2
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "docs/photos-fond-noir/base-flacon-etiquette-vierge.png")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public/products")
F = "/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf"

# id, dose (nom de fichier), nom sur l'étiquette, dosage, type, lot
PRODUCTS = [
    ("glp3rt", "5-mg", "GLP-3RT", "5 mg", "Lyophilized peptide", "NLR-2026-002"),
    ("glp3rt", "10-mg", "GLP-3RT", "10 mg", "Lyophilized peptide", None),
    ("ghk", "50-mg", "GHK-Copper", "50 mg", "Lyophilized peptide", "NLR-2027-003"),
    ("motsc", "10-mg", "MOTS-c", "10 mg", "Lyophilized peptide", None),
    ("bpc157", "10-mg", "BPC-157", "10 mg", "Lyophilized peptide", None),
    ("tb500", "5-mg", "TB-500", "5 mg", "Lyophilized peptide", None),
    ("semax", "5-mg", "Semax", "5 mg", "Lyophilized peptide", None),
    ("selank", "5-mg", "Selank", "5 mg", "Lyophilized peptide", None),
    ("kpv", "10-mg", "KPV", "10 mg", "Lyophilized peptide", None),
    ("formula03", "70-mg", "GLOW", "70 mg", "Lyophilized blend", None),
    ("formula04", "80-mg", "KLOW", "80 mg", "Lyophilized blend", None),
    ("tesamorelin", "5-mg", "Tesamorelin", "5 mg", "Lyophilized peptide", None),
    ("glutathione", "600-mg", "Glutathione", "600 mg", "Lyophilized powder", "NLR-2027-004"),
]

S = 4                      # suréchantillonnage de l'étiquette
CX, R = 511.5, 176.5       # axe et rayon du flacon (px, image 1024)
TOP, H = 426, 279          # haut de l'étiquette sur les bords, hauteur
CURVE = 22                 # creux de l'ellipse (vue légèrement plongeante)
FW = int(math.pi * R)      # largeur « à plat » de la moitié visible
INK, MUTE, PINK = (246, 238, 241), (190, 168, 178), (206, 111, 150)


def font(w, size):
    local = os.path.join(ROOT, "scripts/fonts", f"Poppins-{w}.ttf")
    return ImageFont.truetype(local if os.path.exists(local) else F % w, int(size * S))


def spaced(d, xy, text, f, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track * S
    return x


def logo(d, x, y, s):
    k = s / 48 * S
    P = lambda a, b: (x + a * k, y + b * k)
    for (a, b, c, e, col) in [(19, 20, 31, 15, PINK), (34, 14, 35, 28, PINK), (19, 20, 33, 30, INK), (17, 21, 12, 30, (180, 185, 201))]:
        d.line([P(a, b), P(c, e)], fill=col, width=max(1, int(2.2 * k)))
    for (a, b, r, col) in [(34, 12, 5.5, PINK), (18, 19, 5, INK), (34, 31, 5, INK), (11, 32, 3.8, (180, 185, 201))]:
        d.ellipse([P(a - r, b - r), P(a + r, b + r)], fill=col)


def qr(data, px):
    enc = cv2.QRCodeEncoder.create()
    m = enc.encode(data)
    img = Image.fromarray(m).convert("L").resize((px, px), Image.NEAREST)
    return img


def label_art(name, dose, kind, lot):
    W, Hh = FW * S, H * S
    art = Image.new("RGBA", (W, Hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    L = W / 2 - 128 * S          # marge gauche du contenu (à plat)
    Rr = W / 2 + 128 * S
    # en-tête : logo + NOVALYX
    logo(d, L - 2 * S, 30 * S, 22)
    spaced(d, (L + 22 * S, 31 * S), "NOVALYX", font("Regular", 15), INK, 3.2)
    spaced(d, (L + 23 * S, 52 * S), "RESEARCH · PARIS", font("Medium", 6.8), MUTE, 1.5)
    # QR vers le lot (ou la page Analyses)
    url = "https://novalyxresearch.com/analyses" + (f"?lot={lot}" if lot else "")
    # QR à la taille réelle de l'étiquette imprimée (environ un tiers de la hauteur)
    QS = 92
    q = qr(url, (QS - 8) * S)
    # QR adouci : fond crème, modules prune très foncé, coins arrondis, fin contour rose
    CREAM, INKQ = (246, 241, 237), (10, 3, 6)
    tile = Image.new("RGBA", (QS * S, QS * S), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle([0, 0, QS * S - 1, QS * S - 1], radius=6 * S, fill=CREAM + (255,), outline=PINK + (255,), width=max(1, int(0.9 * S)))
    qc = Image.new("RGBA", q.size, CREAM + (255,))
    qc.paste(Image.new("RGBA", q.size, INKQ + (255,)), (0, 0), q.point(lambda v: 255 - v))
    tile.alpha_composite(qc, (4 * S, 4 * S))
    art.alpha_composite(tile, (int(Rr - QS * S), int(22 * S)))
    # nom + dosage
    # nom + dosage, sous le QR (jamais par-dessus)
    size = 40
    while size > 24:
        fN = font("ExtraLight", size)
        if d.textlength(name, font=fN) + 8 * S + d.textlength(dose, font=font("Light", 13)) <= Rr - L:
            break
        size -= 1
    y0 = 118
    d.text((L, y0 * S), name, font=fN, fill=INK)
    nx = L + d.textlength(name, font=fN) + 8 * S
    d.text((nx, y0 * S + (size - 13) * S * 0.78), dose, font=font("Light", 13), fill=MUTE)
    # filet rose
    d.line([(L, 172 * S), (Rr, 172 * S)], fill=PINK, width=int(0.7 * S))
    # mentions
    fs = font("Regular", 8.2)
    d.text((L, 180 * S), f"{kind} · Store dry, away from light", font=fs, fill=MUTE)
    spaced(d, (L, 198 * S), "FOR RESEARCH USE ONLY · NOT FOR HUMAN OR VETERINARY USE", font("Medium", 6.9), INK, 0.15)
    if lot:
        spaced(d, (L, 216 * S), f"LOT {lot}", font("Medium", 8.4), MUTE, 0.9)
    return art


def wrap(base, art):
    """Courbe l'étiquette à plat sur le cylindre et l'ombre comme la lumière du flacon."""
    a = np.asarray(art).astype(np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]                                   # prémultiplié
    a = cv2.GaussianBlur(a, (0, 0), S * 0.45)                  # préfiltre : lettres nettes sans crénelage
    Wf, Hf = art.size
    out = np.asarray(base).astype(np.float32) / 255.0
    x0, x1 = int(CX - R) + 2, int(CX + R) - 2
    xs = np.arange(x0, x1)
    u = np.clip((xs - CX) / R, -0.999, 0.999)
    th = np.arcsin(u)
    fx = (th * R + FW / 2) * S                      # abscisse à plat
    shade = 0.45 + 0.55 * np.cos(th) ** 1.5          # plus sombre vers les bords
    top = TOP + CURVE * np.cos(th)
    ys = np.arange(TOP - 2, TOP + CURVE + H + 4)
    mapx = np.zeros((len(ys), len(xs)), np.float32)
    mapy = np.zeros_like(mapx)
    for j, xx in enumerate(xs):
        mapx[:, j] = fx[j]
        mapy[:, j] = (ys - top[j]) * S
    warped = cv2.remap(a, mapx, mapy, cv2.INTER_AREA if False else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    # anti-crénelage : flou léger à l'échelle 1
    al = warped[..., 3:4] * shade[None, :, None]
    rgb = warped[..., :3] / np.maximum(warped[..., 3:4], 1e-4)
    # fond de l'étiquette foncé à la couleur du site (#0E0509), bords adoucis
    yy = ys[:, None].astype(np.float32)
    inside = np.clip(yy - (top[None, :] + 0.5), 0, 1.5) / 1.5 * np.clip((top[None, :] + H - 0.5) - yy, 0, 1.5) / 1.5
    dark = 1 - 0.55 * inside[..., None]
    out[ys[0]:ys[-1] + 1, x0:x1, :3] *= dark
    region = out[ys[0]:ys[-1] + 1, x0:x1, :3]
    out[ys[0]:ys[-1] + 1, x0:x1, :3] = region * (1 - al) + rgb * al
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))


BLUE = {"ghk", "formula03", "formula04"}      # poudre bleu cuivre (GHK-Cu, GLOW, KLOW)


def blue_powder(img):
    a = np.asarray(img).astype(np.float32) / 255.0
    lum = a.mean(2)
    m = np.zeros_like(lum)
    m[722:915, 340:686] = 1
    m *= np.clip((lum - 0.22) / 0.22, 0, 1)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    blue = np.array([0.13, 0.19, 0.62], np.float32)
    tint = blue * (0.12 + 0.78 * lum[..., None] ** 1.6)
    tint = np.clip(tint + 0.05 * (lum[..., None] ** 8), 0, 1)        # petits reflets clairs sur les cristaux
    return Image.fromarray((np.clip(a * (1 - m) + tint * m, 0, 1) * 255).astype(np.uint8))


def vial_mask(w, h):
    """Silhouette du flacon (capsule + corps) pour superposer les rangées du kit."""
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([336, 56, 688, 214], 26, fill=255)      # capsule
    d.rounded_rectangle([340, 180, 684, 320], 14, fill=255)     # sertissage
    d.rectangle([384, 300, 640, 360], fill=255)                  # col
    d.rounded_rectangle([333, 330, 691, 912], 34, fill=255)     # corps
    return m.filter(ImageFilter.GaussianBlur(1.6))


def kit(single, mask):
    W = 1200
    # fond prune très sombre, lumière douce venant du haut, vignettage
    yy, xx = np.mgrid[0:W, 0:W].astype(np.float32) / W
    spot = np.exp(-(((xx - 0.5) / 0.55) ** 2 + ((yy - 0.30) / 0.42) ** 2))
    bg = np.array([14, 5, 9], np.float32) + spot[..., None] * np.array([34, 12, 22], np.float32)
    vig = 1 - 0.45 * np.clip(((xx - 0.5) ** 2 + (yy - 0.5) ** 2) / 0.5, 0, 1)
    canvas = Image.fromarray(np.clip(bg * vig[..., None], 0, 255).astype(np.uint8))
    crop = single.crop((318, 40, 706, 1000))
    mcrop = mask.crop((318, 40, 706, 1000))
    # zone opaque = la forme exacte de l'étiquette (bords haut et bas en ellipse)
    o = np.zeros((crop.height, crop.width), np.uint8)
    for x in range(int(CX - R) + 2, int(CX + R) - 2):
        t = TOP + CURVE * math.cos(math.asin(max(-0.999, min(0.999, (x - CX) / R))))
        o[int(t - 40 + 1):int(t + H - 40 - 1), x - 318] = 255
    # capsule + sertissage opaques (pixels clairs du haut du flacon)
    lum = np.asarray(crop.convert("L"))
    capm = np.zeros_like(o)
    capm[8:285] = np.where(lum[8:285] > 30, 255, 0)
    capm = cv2.morphologyEx(capm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    o = np.maximum(o, capm)
    opq = Image.fromarray(o).filter(ImageFilter.GaussianBlur(1.0))

    def put(canvas, v, mk, op, box):
        w, h = v.size
        under = canvas.crop((box[0], box[1], box[0] + w, box[1] + h))
        lit = ImageChops.lighter(under, v)
        canvas.paste(lit, box, mk)      # verre transparent
        canvas.paste(v, box, op)        # étiquette et capsule opaques

    n, step = 5, (W - 150) / 5
    # rangée du fond : 5 flacons juste au-dessus, un peu plus petits, légèrement flous (profondeur de champ).
    # Fusion « éclaircir » : le verre reste transparent sur le fond, comme sur une vraie photo.
    sc = 0.43
    w, h = int(crop.width * sc), int(crop.height * sc)
    v = crop.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
    v = Image.blend(Image.new("RGB", v.size, (0, 0, 0)), v, 0.82)
    mk = mcrop.resize((w, h), Image.LANCZOS)
    op = opq.resize((w, h), Image.LANCZOS)
    for i in range(n):
        cx = 75 + step * (i + 0.5)
        put(canvas, v, mk, op, (int(cx - w / 2), 215))
    # ombre de contact au sol
    sh = Image.new("L", (W, W), 0)
    ImageDraw.Draw(sh).ellipse([40, 930, W - 40, 990], fill=140)
    canvas = Image.composite(Image.new("RGB", (W, W), (4, 1, 3)), canvas, sh.filter(ImageFilter.GaussianBlur(22)))
    # rangée de devant, nette, avec reflet sur le sol
    sc = 0.47
    w, h = int(crop.width * sc), int(crop.height * sc)
    v = crop.resize((w, h), Image.LANCZOS)
    mk = mcrop.resize((w, h), Image.LANCZOS)
    op = opq.resize((w, h), Image.LANCZOS)
    y = 520
    body = int(h * 0.905)
    for i in range(n):
        cx = 75 + step * (i + 0.5)
        ref = v.crop((0, int(body * 0.6), w, body)).transpose(Image.FLIP_TOP_BOTTOM)
        fade = Image.linear_gradient("L").resize(ref.size).point(lambda t: int((255 - t) * 0.20))
        rm = Image.composite(fade, Image.new("L", ref.size, 0), mk.crop((0, int(body * 0.6), w, body)).transpose(Image.FLIP_TOP_BOTTOM))
        canvas.paste(ref.filter(ImageFilter.GaussianBlur(1.5)), (int(cx - w / 2), y + body), rm)
        put(canvas, v, mk, op, (int(cx - w / 2), y))
    # grain photo léger
    a = np.asarray(canvas).astype(np.float32)
    a += np.random.default_rng(7).normal(0, 2.2, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def main():
    base = Image.open(BASE).convert("RGB")
    mask = vial_mask(*base.size)
    os.makedirs(os.path.join(OUT, "kit"), exist_ok=True)
    for pid, d, name, dose, kind, lot in PRODUCTS:
        b = blue_powder(base) if pid in BLUE else base
        single = wrap(b, label_art(name, dose, kind, lot))
        big = single.resize((1200, 1200), Image.LANCZOS)
        big.save(os.path.join(OUT, f"{pid}-{d}.jpg"), quality=90, optimize=True, progressive=True)
        kit_img = kit(single, mask)
        kit_img.save(os.path.join(OUT, "kit", f"{pid}-{d}.jpg"), quality=88, optimize=True, progressive=True)
        # copies WebP chargées en priorité par le site (public/products/w480, w1200)
        for w in (480, 1200):
            for sub, img in (("", big), ("kit/", kit_img)):
                dst = os.path.join(OUT, f"w{w}", sub)
                os.makedirs(dst, exist_ok=True)
                img.resize((w, w), Image.LANCZOS).save(os.path.join(dst, f"{pid}-{d}.webp"), quality=82, method=6)
        print("ok", pid, d)


if __name__ == "__main__":
    main()
