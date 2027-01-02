"""Photos produit sur fond noir (thème foncé).
Part du flacon de base (docs/photos-fond-noir/base-flacon-etiquette-vierge.png, étiquette vierge,
fait avec ElevenLabs), écrit l'étiquette de chaque produit en Poppins, la courbe sur le flacon,
puis compose la photo « kit de 10 flacons ».
Usage : python3 scripts/photos-fond-noir.py [dossier_sortie]   (par défaut public/products)
"""
import math, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
    q = qr(url, 38 * S)
    tile = Image.new("RGBA", (42 * S, 42 * S), (246, 238, 241, 255))
    tile.paste(Image.merge("RGBA", [q, q, q, Image.new("L", q.size, 255)]), (2 * S, 2 * S))
    art.alpha_composite(tile, (int(Rr - 42 * S), int(26 * S)))
    # nom + dosage
    size = 44
    while size > 24:
        fN = font("ExtraLight", size)
        if d.textlength(name, font=fN) + 8 * S + d.textlength(dose, font=font("Light", 13)) <= Rr - L:
            break
        size -= 1
    d.text((L, 98 * S), name, font=fN, fill=INK)
    nx = L + d.textlength(name, font=fN) + 8 * S
    d.text((nx, 98 * S + (size - 13) * S * 0.78), dose, font=font("Light", 13), fill=MUTE)
    # filet rose
    d.line([(L, 160 * S), (Rr, 160 * S)], fill=PINK, width=int(1.4 * S))
    # mentions
    fs = font("Regular", 8.2)
    d.text((L, 168 * S), f"{kind} · Store dry, away from light", font=fs, fill=MUTE)
    spaced(d, (L, 186 * S), "FOR RESEARCH USE ONLY · NOT FOR HUMAN OR VETERINARY USE", font("Medium", 6.9), INK, 0.15)
    if lot:
        spaced(d, (L, 204 * S), f"LOT {lot}", font("Medium", 8.4), MUTE, 0.9)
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
    canvas = Image.new("RGB", (W, W), (14, 5, 9))
    g = Image.new("L", (W, W), 0)
    gd = ImageDraw.Draw(g)
    gd.ellipse([-200, -500, W + 200, 700], fill=38)              # halo discret en haut
    glow = Image.new("RGB", (W, W), (46, 16, 30))
    canvas = Image.composite(glow, canvas, g.filter(ImageFilter.GaussianBlur(160)))
    crop = single.crop((318, 40, 706, 1000))
    mcrop = mask.crop((318, 40, 706, 1000))
    rows = [(0.44, 200, 0.80), (0.47, 515, 1.0)]                 # (échelle, y, luminosité)
    for sc, y, lum in rows:
        w, h = int(crop.width * sc), int(crop.height * sc)
        v = crop.resize((w, h), Image.LANCZOS)
        if lum < 1:
            v = Image.blend(Image.new("RGB", v.size, (14, 5, 9)), v, lum)
        mk = mcrop.resize((w, h), Image.LANCZOS)
        n = 5
        step = (W - 120) / n
        off = 0 if sc > 0.45 else step * 0.0
        for i in range(n):
            cx = 60 + step * (i + 0.5) + off
            if lum == 1.0:                                        # reflet doux sur le sol
                body = int(h * 0.905)
                ref = v.crop((0, int(body * 0.62), w, body)).transpose(Image.FLIP_TOP_BOTTOM)
                fade = Image.linear_gradient("L").resize(ref.size).point(lambda t: int((255 - t) * 0.22))
                rm = Image.composite(fade, Image.new("L", ref.size, 0), mk.crop((0, int(body * 0.62), w, body)).transpose(Image.FLIP_TOP_BOTTOM))
                canvas.paste(ref, (int(cx - w / 2), y + body), rm)
            canvas.paste(v, (int(cx - w / 2), y), mk)
    return canvas


def main():
    base = Image.open(BASE).convert("RGB")
    mask = vial_mask(*base.size)
    os.makedirs(os.path.join(OUT, "kit"), exist_ok=True)
    for pid, d, name, dose, kind, lot in PRODUCTS:
        single = wrap(base, label_art(name, dose, kind, lot))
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
