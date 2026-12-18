"""Keyword baseline: rank ICD-10-CM codes for every ICD-9-CM code with TF-IDF."""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

from load_data import load_icd9, load_icd10


TOP_K = 10    # how many ICD-10 suggestions to keep per ICD-9 code
BATCH = 500   # how many ICD-9 codes to score at once (keeps memory use low)
OUT_FILE = Path(__file__).resolve().parent.parent / "results" / "tfidf_top10.csv"


def main():
    icd9 = load_icd9()
    icd10 = load_icd10()
    print(f"Loaded {len(icd9):,} ICD-9 codes and {len(icd10):,} ICD-10 codes")

    vectorizer = TfidfVectorizer(lowercase=True, stop_words="english", sublinear_tf=True)
    target_vectors = vectorizer.fit_transform(icd10["description"])
    source_vectors = vectorizer.transform(icd9["description"])
    print(f"Vocabulary size: {len(vectorizer.vocabulary_):,} words")

    icd9_codes = icd9["code"].to_numpy()
    icd10_codes = icd10["code"].to_numpy()
    results = []

    for start in range(0, len(icd9), BATCH):
        batch = source_vectors[start:start + BATCH]
        scores = (batch @ target_vectors.T).toarray()
        top = np.argpartition(-scores, TOP_K, axis=1)[:, :TOP_K]
        for row, candidates in enumerate(top):
            ordered = candidates[np.argsort(-scores[row, candidates], kind="stable")]
            for rank, col in enumerate(ordered, start=1):
                results.append((icd9_codes[start + row], rank, icd10_codes[col],
                                round(float(scores[row, col]), 4)))
        print(f"  scored {min(start + BATCH, len(icd9)):,} / {len(icd9):,}")

    out = pd.DataFrame(results, columns=["icd9_code", "rank", "icd10_code", "score"])
    OUT_FILE.parent.mkdir(exist_ok=True)
    out.to_csv(OUT_FILE, index=False)
    print(f"Saved {len(out):,} rows to {OUT_FILE}")

if __name__ == "__main__":
    main()

