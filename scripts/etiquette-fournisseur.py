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
    """Version épurée : marque, nom + dosage, filet, mention recherche et batch. Rien d'autre."""
    W, H = int(W_MM * MM), int(H_MM * MM)
    im = Image.new("RGB", (W, H), t["bg"])
    d = ImageDraw.Draw(im)
    L, R = 3.2 * MM, W - 3.2 * MM
    # marque seule, petite et très espacée
    logo(d, L - 0.3 * MM, 2.9 * MM, 3.0, t)
    spaced(d, L + 3.4 * MM, 3.0 * MM, "NOVALYX", font("Regular", 4.4), t["ink"], 0.75)
    # nom + dosage, au centre de l'étiquette
    pt = 12
    while pt > 8:
        fN = font("ExtraLight", pt)
        if d.textlength(name, font=fN) + 1.2 * MM + d.textlength(dose, font=font("Light", 4.6)) <= R - L:
            break
        pt -= 0.5
    base = 11.6 * MM
    d.text((L, base), name, font=fN, fill=t["ink"], anchor="ls")
    d.text((L + d.textlength(name, font=fN) + 1.2 * MM, base), dose, font=font("Light", 4.6), fill=t["mute"], anchor="ls")
    # filet rose très fin
    y = 13.9 * MM
    d.line([(L, y), (R, y)], fill=t["pink"], width=max(1, int(0.07 * MM)))
    # bas : mention obligatoire à gauche, batch à droite
    fm = font("Medium", 2.2)
    d.text((L, y + 1.5 * MM), "RESEARCH USE ONLY · NOT FOR HUMAN OR VETERINARY USE", font=fm, fill=t["mute"])
    bt = f"BATCH: {batch}"
    tw = sum(d.textlength(c, font=fm) + 0.1 * MM for c in bt) - 0.1 * MM
    spaced(d, R - tw, y + 1.5 * MM, bt, fm, t["mute"], 0.1)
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
