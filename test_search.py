import warnings
warnings.filterwarnings("ignore")
import io, contextlib
import pandas as pd
from retriever import retrieve, _db

print("PDFs in database:", {m.get("source") for m in _db.get()["metadatas"]})

df = pd.read_csv("data/eval_set.csv")
df = df[df["type"] != "out_of_scope"]

for k in [4, 6, 8]:
    for score in [0.0, 0.2]:
        hits = 0
        for _, row in df.iterrows():
            with contextlib.redirect_stdout(io.StringIO()):
                chunks = retrieve(row["question"], k=k, min_score=score)
            if any(str(row["expected_source"]) in str(c["source"]) for c in chunks):
                hits += 1
        print("k =", k, " min_score =", score, " found:", hits, "of", len(df))