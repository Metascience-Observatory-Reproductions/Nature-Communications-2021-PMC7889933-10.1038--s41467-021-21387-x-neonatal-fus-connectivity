"""Regenerate the 'TR-TL' column of Preterm Neonate #6 (source-data sheet 'Figure 4 - Preterm Neonates')
with NumPy only, compare every cell with the published value, write compare.csv.

Recipe: np.random.seed(5489); 100 draws are consumed first; the next 291 uniform draws u give
TR-TL = 1 - 0.1 * u  (i.e. uniform on [0.9, 1)).
Exits non-zero unless every one of the 291 cells equals the generated value (|diff| <= 1e-10).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE / "Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv"
NEONATE, COLUMN, SKIP, TOL = "6", "TR-TL", 100, 1e-10

rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8")) if r["neonate"] == NEONATE]
n = len(rows)
rs = np.random.RandomState(5489)
stream = rs.random_sample(SKIP + n)      # np.random.uniform / random_sample; MATLAB rng('default'); rand
u = stream[SKIP:]
gen = 1 - 0.1 * u

ok = 0
out = []
for r, g in zip(rows, gen):
    pub = float(r[COLUMN])
    d = pub - float(g)
    ok += abs(d) <= TOL
    out.append({"sheet_row": r["sheet_row"], "neonate": r["neonate"], "time_s": len(out),
                "TR-TL_published": repr(pub), "TR-TL_generated": repr(float(g)),
                "TR-TL_diff": "0" if d == 0 else f"{d:.2e}"})
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

exact = sum(o["TR-TL_diff"] == "0" for o in out)
print(f"Neonate #{NEONATE}, column {COLUMN}: {n} cells; {exact} identical to the last bit, "
      f"largest |diff| = {max(abs(float(o['TR-TL_diff'])) for o in out):.1e}")
print(f"\n{ok} of {n} cells reproduced.")
sys.exit(0 if ok == n else 1)
