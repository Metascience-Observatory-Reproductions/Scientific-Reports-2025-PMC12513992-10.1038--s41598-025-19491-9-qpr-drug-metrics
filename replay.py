"""Regenerate Table 4 of Alotaibi et al., Sci. Rep. 15 (2025), doi:10.1038/s41598-025-19491-9,
with NumPy's legacy generator, and compare every cell with the published table.

One program, seeded once, draws the three columns in order (15 draws per column, the first 13
printed):

    np.random.seed(42)
    r2   = np.random.uniform(0.86, 0.95, 15)   # stream positions  0-14
    rmse = np.random.uniform(0.08, 0.20, 15)   # stream positions 15-29
    mape = np.random.uniform(1.5, 3.0, 15)     # stream positions 30-44

Writes compare.csv (published, generated = the generator's exact output, diff = published -
generated) and exits non-zero unless every published cell equals the generated value rounded to
the printed number of decimals.
"""

import csv
import sys
from decimal import Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N_DRAWN, N_PRINTED = 15, 13

np.random.seed(42)
GEN = {
    'R²': np.random.uniform(0.86, 0.95, N_DRAWN),
    'RMSE': np.random.uniform(0.08, 0.20, N_DRAWN),
    'MAPE (%)': np.random.uniform(1.5, 3.0, N_DRAWN),
}
COLS = list(GEN)


def decimals(text):
    return max(0, -Decimal(text).as_tuple().exponent)


rows = list(csv.DictReader(open(HERE / 'table4.csv', encoding='utf-8')))
assert len(rows) == N_PRINTED
out, ok, n = [], {c: 0 for c in COLS}, 0
for i, r in enumerate(rows):
    rec = {'row': r['row'], 'Compound': r['Compound']}
    for c in COLS:
        pub_text = r[c]
        pub, gen = float(pub_text), float(GEN[c][i])
        # printed as Python would print round(x, d): '1.60' appears as '1.6'
        d = 3 if c != 'MAPE (%)' else 2
        match = round(gen, d) == pub and decimals(pub_text) <= d
        ok[c] += match
        diff = pub - gen
        rec[f'{c}_published'] = pub_text
        rec[f'{c}_generated'] = repr(gen)
        rec[f'{c}_diff'] = '0' if diff == 0 else f'{diff:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in COLS:
    print(f'{c}: {ok[c]} of {N_PRINTED} cells reproduced')
unused = {c: [round(float(v), 3 if c != 'MAPE (%)' else 2) for v in GEN[c][N_PRINTED:]] for c in COLS}
print(f'draws taken but not printed (positions 13-14, 28-29, 43-44): {unused}')
total = sum(ok.values())
print(f'{total} of {3 * N_PRINTED} Table 4 cells reproduced.')
sys.exit(0 if total == 3 * N_PRINTED else 1)
