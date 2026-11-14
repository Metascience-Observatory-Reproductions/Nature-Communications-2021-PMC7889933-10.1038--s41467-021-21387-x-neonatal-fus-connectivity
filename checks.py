"""Consistency checks on the source-data sheets that need no random-number generator.
Reads Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv (sheet 'Figure 4 - Preterm Neonates', all six neonates) and
figure2_connectivity_matrices.csv (sheet 'Figure 2 c-d')."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv", encoding="utf-8")))
cols = [c for c in rows[0] if c not in ("sheet_row", "neonate")]
D = {n: {c: np.array([float(r[c]) for r in rows if r["neonate"] == str(n)]) for c in cols} for n in range(1, 7)}

print("1. Rows per neonate in 'Figure 4 - Preterm Neonates' (the Methods give Nt = 300 seconds per acquisition):")
print("   " + ", ".join(f"#{n}: {len(D[n]['TR-TL'])}" for n in D))

t = D[6]["TR-TL"]
print("\n2. Neonate #6, column TR-TL (cosine of the phase shift between TR and TL):")
print(f"   n = {len(t)}, min = {t.min():.6f}, max = {t.max():.6f}, mean = {t.mean():.4f}; "
      f"values >= 0.9996: {(t >= 0.9996).sum()}; values equal to 1: {(t == 1).sum()}")
print("   TR-TL range in the other neonates:  " +
      "; ".join(f"#{n}: {D[n]['TR-TL'].min():.3f} to {D[n]['TR-TL'].max():.4f}" for n in range(1, 6)))
print("   counts per tenth of [0.9, 1): " + str(np.histogram(t, bins=10, range=(0.9, 1.0))[0].tolist()))

print("\n3. Do the TR and TL columns carry the same phase? Largest |difference| between the TR and TL")
print("   version of the same pair (FLR-TR/FLR-TL, CGR-TR/CGR-TL, TR-CGL/TL-CGL, TR-FLL/TL-FLL):")
pairs = [("FLR-TR", "FLR-TL"), ("CGR-TR", "CGR-TL"), ("TR-CGL", "TL-CGL"), ("TR-FLL", "TL-FLL")]
for n in range(1, 7):
    m = max(np.abs(D[n][a] - D[n][b]).max() for a, b in pairs)
    print(f"   neonate #{n}: {m:.2e}")
print("   In neonate #6 the four pairs agree to ~1e-13. For real phases this essentially requires that the TR and TL")
print("   phases are identical, and the cosine of a zero phase shift is 1 ('a coefficient of one meant that the")
print("   regions were in-phase', Methods); the published TR-TL for #6 is never 1 (see 2).")
print("   Gap between 1 and the largest published TR-TL in #6: %.2e" % (1 - t.max()))

print("\n4. Figure 2 c-d (Pearson matrices): areas left blank per neonate ('Blank cell corresponds to non-visible areas'):")
F = list(csv.DictReader(open(HERE / "figure2_connectivity_matrices.csv", encoding="utf-8")))
for title in dict.fromkeys(r["block_title"] for r in F):
    B = [r for r in F if r["block_title"] == title]
    blank = [r["area"] for r in B if all(r[a] == "" for a in r if a not in ("sheet_row", "block_title", "area"))]
    print(f"   {title}: blank areas = {', '.join(blank) if blank else 'none'}; "
          f"TR row filled: {any(r['TR'] != '' for r in B if r['area'] == 'FLR')}")

print("\n5. Step of the phase shift between FLR and TR from one second to the next, |change of arccos(FLR-TR)| (radians):")
for n in range(1, 7):
    d = np.abs(np.diff(np.arccos(D[n]["FLR-TR"])))
    print(f"   neonate #{n}: median {np.median(d):.3f}; share of steps in 0.25-0.40: {np.mean((d > 0.25) & (d < 0.40)):.2f}")
print("   (descriptive only; not interpreted)")
