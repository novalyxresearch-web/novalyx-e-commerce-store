"""Étiquette au format du fournisseur : 45 x 20 mm, zone de sécurité à 2 mm des bords.
Même style que les autres étiquettes Novalyx (Poppins ultra fine, filet rose fin), sans QR.
Usage : python3 scripts/etiquette-fournisseur.py  -> docs/etiquettes/fournisseur/<produit>-45x20.png et .pdf
"""
import importlib.util, os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("et", os.path.join(ROOT, "scripts/etiquettes.py"))
et = importlib.util.module_from_spec(spec); spec.loader.exec_module(et)
MM, font, spaced, logo = et.MM, et.font, et.spaced, et.logo
OUT = os.path.join(ROOT, "docs/etiquettes/fournisseur")
W_MM, H_MM, SAFE = 45, 20, 2.2

ITEMS = [("ghk-50mg", "GHK-Copper", "50 mg", "Lyophilized peptide", "NLR-2027-003")]


def label(name, dose, kind, batch, t):
    W, H = int(W_MM * MM), int(H_MM * MM)
    im = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(im)
    L, R = SAFE * MM, W - SAFE * MM
    # en-tête
    logo(d, L - 0.3 * MM, 2.2 * MM, 3.8, t)
    spaced(d, L + 4.0 * MM, 2.3 * MM, "NOVALYX", font("Regular", 5.6), t["ink"], 0.5)
    spaced(d, L + 4.1 * MM, 4.7 * MM, "RESEARCH · PARIS", font("Medium", 2.6), t["mute"], 0.25)
    fb = font("Medium", 3.2)
    bt = f"BATCH: {batch}"
    tw = sum(d.textlength(c, font=fb) + 0.12 * MM for c in bt) - 0.12 * MM
    spaced(d, R - tw, 2.9 * MM, bt, fb, t["ink"], 0.12)
    # nom + dosage
    pt = 13
    while pt > 8:
        fN = font("ExtraLight", pt)
        if d.textlength(name, font=fN) + 1.3 * MM + d.textlength(dose, font=font("Light", 5.2)) <= R - L:
            break
        pt -= 0.5
    base = 6.9 * MM + fN.getmetrics()[0]
    d.text((L, base), name, font=fN, fill=t["ink"], anchor="ls")
    d.text((L + d.textlength(name, font=fN) + 1.3 * MM, base), dose, font=font("Light", 5.2), fill=t["mute"], anchor="ls")
    # filet rose + mentions
    y = 13.6 * MM
    d.line([(L, y), (R, y)], fill=t["pink"], width=max(1, int(0.09 * MM)))
    d.text((L, y + 0.8 * MM), f"{kind} · Store dry, away from light", font=font("Regular", 2.9), fill=t["mute"])
    spaced(d, L, y + 2.6 * MM, "FOR RESEARCH USE ONLY · NOT FOR HUMAN OR VETERINARY USE", font("Medium", 2.55), t["ink"], 0.03)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, name, dose, kind, batch in ITEMS:
        for tn, t in et.THEMES.items():
            im = label(name, dose, kind, batch, t)
            im.save(os.path.join(OUT, f"{slug}-45x20-{tn}.png"), dpi=(et.DPI, et.DPI))
            im.save(os.path.join(OUT, f"{slug}-45x20-{tn}.pdf"), resolution=et.DPI)
            # aperçu avec le cadre de sécurité du fournisseur (pour vérifier, pas à imprimer)
            pv = im.copy(); pd = ImageDraw.Draw(pv)
            pd.rounded_rectangle([1.5 * MM, 1.4 * MM, pv.width - 1.5 * MM, pv.height - 1.4 * MM], radius=int(1.5 * MM), outline=(220, 40, 40), width=3)
            pv.save(os.path.join(OUT, f"apercu-cadre-{slug}-{tn}.png"))
        print("ok", slug)


if __name__ == "__main__":
    main()
