"""Étiquettes de flacon Novalyx, prêtes à imprimer : fond clair et fond foncé.
Format 50 x 22 mm à 600 dpi. QR -> https://novalyxresearch.com/analyses?lot=<lot> (le COA du lot, PDF cliquable).
Usage : python3 scripts/etiquettes.py   -> docs/etiquettes/<produit>-<clair|fonce>.png + planche PDF
"""
import os
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs/etiquettes")
DPI = 600
MM = DPI / 25.4
W_MM, H_MM = 50, 22

PRODUCTS = [
    ("ghk-50mg", "GHK-Copper", "50 mg", "Lyophilized peptide", "NLR-2027-003"),
    ("glp3rt-5mg", "GLP-3RT", "5 mg", "Lyophilized peptide", "NLR-2026-002"),
    ("glutathione-600mg", "Glutathione", "600 mg", "Lyophilized powder", "NLR-2027-004"),
    ("glp3rt-10mg", "GLP-3RT", "10 mg", "Lyophilized peptide", None),
    ("motsc-10mg", "MOTS-c", "10 mg", "Lyophilized peptide", None),
    ("bpc157-10mg", "BPC-157", "10 mg", "Lyophilized peptide", None),
    ("tb500-5mg", "TB-500", "5 mg", "Lyophilized peptide", None),
    ("semax-5mg", "Semax", "5 mg", "Lyophilized peptide", None),
    ("selank-5mg", "Selank", "5 mg", "Lyophilized peptide", None),
    ("kpv-10mg", "KPV", "10 mg", "Lyophilized peptide", None),
    ("glow-70mg", "GLOW", "70 mg", "BPC-157 · GHK-Cu · TB-500", None),
    ("klow-80mg", "KLOW", "80 mg", "BPC-157 · GHK-Cu · TB-500 · KPV", None),
    ("tesamorelin-5mg", "Tesamorelin", "5 mg", "Lyophilized peptide", None),
]

THEMES = {
    "fonce": dict(bg=(14, 5, 9), ink=(247, 243, 240), mute=(198, 182, 191), pink=(206, 111, 150), node=(247, 243, 240)),
    "clair": dict(bg=(250, 246, 244), ink=(42, 15, 28), mute=(120, 92, 106), pink=(127, 47, 81), node=(42, 15, 28)),
}


def font(w, pt):
    local = os.path.join(ROOT, "scripts/fonts", f"Poppins-{w}.ttf")
    path = local if os.path.exists(local) else f"/usr/share/fonts/truetype/google-fonts/Poppins-{w}.ttf"
    return ImageFont.truetype(path, int(pt * DPI / 72))


def spaced(d, x, y, text, f, fill, track_mm):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track_mm * MM
    return x


def logo(d, x, y, size_mm, t):
    k = size_mm * MM / 48
    P = lambda a, b: (x + a * k, y + b * k)
    grey = (180, 185, 201)
    for (a, b, c, e, col) in [(19, 20, 31, 15, t["pink"]), (34, 14, 35, 28, t["pink"]), (19, 20, 33, 30, t["node"]), (17, 21, 12, 30, grey)]:
        d.line([P(a, b), P(c, e)], fill=col, width=max(2, int(2.2 * k)))
    for (a, b, r, col) in [(34, 12, 5.5, t["pink"]), (18, 19, 5, t["node"]), (34, 31, 5, t["node"]), (11, 32, 3.8, grey)]:
        d.ellipse([P(a - r, b - r), P(a + r, b + r)], fill=col)


def qr(url, px, t):
    m = cv2.QRCodeEncoder.create().encode(url)
    img = Image.fromarray(m).convert("L").resize((px, px), Image.NEAREST)
    # QR toujours sombre sur clair (lisible par tous les téléphones)
    return img


def label(name, dose, kind, lot, t, with_qr=False):
    W, H = int(W_MM * MM), int(H_MM * MM)
    im = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(im)
    L, R = 3.2 * MM, W - 3.2 * MM
    # en-tête
    logo(d, L - 0.4 * MM, 2.3 * MM, 4.2, t)
    spaced(d, L + 4.4 * MM, 2.35 * MM, "NOVALYX", font("Regular", 6.2), t["ink"], 0.55)
    spaced(d, L + 4.5 * MM, 5.0 * MM, "RESEARCH · PARIS", font("Medium", 2.9), t["mute"], 0.28)
    tile = None
    if with_qr:
        # QR vers le COA du lot
        url = "https://novalyxresearch.com/analyses" + (f"?lot={lot}" if lot else "")
        qs = int(7.4 * MM)
        q = qr(url, qs, t)
        pad = int(0.5 * MM)
        # QR adouci : fond crème, modules prune très foncé, coins arrondis, fin contour rose
        CREAM, INKQ = (246, 241, 237), (10, 3, 6)
        tw = qs + 2 * pad
        tile = Image.new("RGB", (tw, tw), t["bg"])
        ImageDraw.Draw(tile).rounded_rectangle([0, 0, tw - 1, tw - 1], radius=int(0.6 * MM), fill=CREAM, outline=t["pink"], width=max(1, int(0.08 * MM)))
        qc = Image.new("RGB", q.size, CREAM)
        qc.paste(Image.new("RGB", q.size, INKQ), (0, 0), q.point(lambda v: 255 - v))
        tile.paste(qc, (pad, pad))
        im.paste(tile, (int(R - tile.width), int(1.9 * MM)))
        d.text((R - tile.width / 2, 1.9 * MM + tile.height + 0.5 * MM), "COA", font=font("Medium", 2.6), fill=t["mute"], anchor="mt")
    # nom + dosage (Poppins ExtraLight)
    maxw = R - (tile.width + 1.5 * MM if tile else 0) - L
    pt = 17
    while pt > 8:
        fN = font("ExtraLight", pt)
        if d.textlength(name, font=fN) + 1.4 * MM + d.textlength(dose, font=font("Light", 5.4)) <= maxw:
            break
        pt -= 0.5
    y_name = 8.1 * MM
    base = y_name + fN.getmetrics()[0]
    d.text((L, base), name, font=fN, fill=t["ink"], anchor="ls")
    d.text((L + d.textlength(name, font=fN) + 1.4 * MM, base), dose, font=font("Light", 5.4), fill=t["mute"], anchor="ls")
    # filet + mentions
    y = 15.0 * MM
    d.line([(L, y), (R, y)], fill=t["pink"], width=max(1, int(0.09 * MM)))
    d.text((L, y + 0.9 * MM), f"{kind} · Store dry, away from light · 2–8 °C after reconstitution", font=font("Regular", 3.0), fill=t["mute"])
    spaced(d, L, y + 2.9 * MM, "FOR RESEARCH USE ONLY · NOT FOR HUMAN OR VETERINARY USE", font("Medium", 2.9), t["ink"], 0.05)
    if lot:
        spaced(d, L, y + 4.8 * MM, f"LOT {lot}", font("Medium", 3.1), t["mute"], 0.12)
    if not with_qr:
        d.text((R, y + 4.8 * MM), "Verify · novalyxresearch.com/analyses", font=font("Regular", 2.8), fill=t["mute"], anchor="ra")
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = []
    for slug, name, dose, kind, lot in PRODUCTS:
        for tn, t in THEMES.items():
            im = label(name, dose, kind, lot, t)                       # flacon : sans QR
            im.save(os.path.join(OUT, f"{slug}-{tn}.png"), dpi=(DPI, DPI))
            pages.append(im)
            bx = label(name, dose, kind, lot, t, with_qr=True)         # boîte du kit : avec QR
            bx.save(os.path.join(OUT, f"boite-{slug}-{tn}.png"), dpi=(DPI, DPI))
            pages.append(bx)
    # planche A4 : toutes les étiquettes, pour imprimer ou envoyer au fournisseur
    A4 = (int(210 * MM), int(297 * MM))
    sheet = Image.new("RGB", A4, (255, 255, 255))
    x0, y0, gx, gy = int(15 * MM), int(15 * MM), int(8 * MM), int(6 * MM)
    x, y = x0, y0
    for im in pages:
        if x + im.width > A4[0] - x0:
            x, y = x0, y + im.height + gy
        sheet.paste(im, (x, y))
        x += im.width + gx
    sheet.save(os.path.join(OUT, "planche-etiquettes-A4.pdf"), resolution=DPI)
    print(len(pages), "étiquettes")


if __name__ == "__main__":
    main()
