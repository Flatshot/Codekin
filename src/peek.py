"""Show the TF-IDF top 10 for one ICD-9 code, with descriptions and the official mapping."""

import sys
from pathlib import Path

import pandas as pd

from load_data import load_icd9, load_icd10, read_table

RESULTS = Path(__file__).resolve().parent.parent / "results" / "tfidf_top10.csv"

code = sys.argv[1] if len(sys.argv) > 1 else "4280"

icd9 = load_icd9().set_index("code")["description"]
if code not in icd9.index:
    sys.exit(f"{code} is not in ICD_9_Stage. Type it without a decimal point, e.g. 4280")

top = pd.read_csv(RESULTS, dtype={"icd9_code": str, "icd10_code": str})
icd10 = load_icd10().set_index("code")["description"]
gem = read_table('select icd9_code, icd10_code from "ICD_9_to_10"')
official = set(gem.loc[gem["icd9_code"] == code, "icd10_code"].dropna())

print(f"{code} - {icd9[code]}")
print(f"Official mapping: {', '.join(sorted(official)) or 'none (no map)'}")

for _, r in top[top["icd9_code"] == code].iterrows():
    mark = "<-- official" if r["icd10_code"] in official else ""
    print(f"  {r['rank']:>2}. {r['icd10_code']:<8} {r['score']:.3f}  {icd10[r['icd10_code']]}  {mark}")