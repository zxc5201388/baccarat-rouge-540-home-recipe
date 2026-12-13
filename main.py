import os

ENTRY = "Ruby Veil — an original BR540-inspired home recipe, 10 ml at 20%. Buy pre-diluted materials from a perfumery supplier: ambroxan, Iso E Super, Hedione, ethyl maltol, jasmine absolute, saffron, fir balsam, cedarwood and low-atranol oakmoss; use a 0.01 g scale, glass vial and pipettes. Concentrate, 2.00 ml: ambroxan 10% 0.60, Iso E Super 0.50, Hedione 0.30, ethyl maltol 10% 0.20, jasmine absolute 10% 0.15, fir balsam 10% 0.10, cedarwood 0.08, saffron 1% 0.05, oakmoss 10% 0.02. Blend the amber base first, add jasmine and saffron last, cap and rest 48 hours. Add 8.00 ml perfumer's alcohol. Macerate 4 weeks in a cool, dark place, shaking weekly; it is ready when saffron has softened into sweet amber on a blotter after 6 hours. Patch-test first, wear 1–2 sprays on pulse points without rubbing, store cool, dark and upright, and use within 12 months."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
