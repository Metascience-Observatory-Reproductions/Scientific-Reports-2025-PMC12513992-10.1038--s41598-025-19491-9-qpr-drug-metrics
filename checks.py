"""Consistency checks on Table 4 that need no random-number generator.

Reads table4.csv (Table 4 as published) and prints numbered observations.
"""

import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'table4.csv', encoding='utf-8')))
COLS = ['R²', 'RMSE', 'MAPE (%)']
val = {c: [float(r[c]) for r in rows] for c in COLS}

print('1. Ranges of the printed values (the generator ranges are 0.86-0.95, 0.08-0.20, 1.5-3.0):')
for c in COLS:
    print(f'   {c}: min {min(val[c])}, max {max(val[c])}, n = {len(val[c])}')
print(f'   The Generalizability section says R² is "above 0.86"; the smallest printed R² is '
      f'{min(val["R²"])} ({rows[val["R²"].index(min(val["R²"]))]["Compound"]}).')

print('2. Printed decimals per column:')
for c in COLS:
    dec = Counter(max(0, -Decimal(r[c]).as_tuple().exponent) for r in rows)
    print(f'   {c}: {dict(sorted(dec.items()))}')
short = [r for r in rows if r['MAPE (%)'] == '1.6']
print(f'   MAPE has {len(short)} cell with one decimal ({short[0]["Compound"]}: {short[0]["MAPE (%)"]}); '
      f'Python prints round(1.5976, 2) as {round(1.5976, 2)}, dropping the trailing zero.')

print('3. Repeated values:')
for c in COLS:
    rep = {v: [r['Compound'] for r in rows if r[c] == v] for v, k in Counter(r[c] for r in rows).items() if k > 1}
    print(f'   {c}: {rep if rep else "none"}')

# Titles of the four references the Generalizability section cites for the drug data (refs 33-36),
# copied from the article's reference list.
REFS = {
    33: 'Determination of solubility of aprepitant (an antiemetic drug for chemotherapy) in supercritical carbon dioxide: empirical and thermodynamic models',
    34: 'Studies on solubility measurement of Codeine phosphate (pain reliever drug) in supercritical carbon dioxide and modeling',
    35: 'Determination of the solubility of the repaglinide drug in supercritical carbon dioxide: experimental data and thermodynamic modeling',
    36: 'Solubilities of flutamide, dutasteride, and finasteride as antiandrogenic agents, in supercritical carbon dioxide: measurement and correlation',
}
named, not_named = [], []
for r in rows:
    drug = r['Compound'].split()[0].lower()
    hit = [k for k, t in REFS.items() if drug in t.lower()]
    (named if hit else not_named).append(f'{r["Compound"]}' + (f' (ref {hit[0]})' if hit else ''))
print(f'4. Compounds named in the titles of refs 33-36: {len(named)} of {len(rows)}: {", ".join(named)}.')
print(f'   Not named in any of them ({len(not_named)}): {", ".join(not_named)}.')
print('   Ref 36 also names flutamide and finasteride, which are not in Table 4.')
