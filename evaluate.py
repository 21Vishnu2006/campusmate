import sys
import time

import pandas as pd

from orchestrator import run

label = sys.argv[1] if len(sys.argv) > 1 else "baseline"
df = pd.read_csv("data/eval_set.csv")
rows = []

for number, (_, r) in enumerate(df.iterrows(), start=1):
    print(f"{number}/{len(df)}: {r['question']}", flush=True)

    start = time.time()
    out = run(r["question"])
    latency = time.time() - start

    sources = [s["source"] for s in out["sources"]]
    if r["expected_source"] == "NONE":
        retrieval_hit = len(sources) == 0
    else:
        retrieval_hit = r["expected_source"] in sources

    answer = out["answer"].lower()
    keywords = str(r["expected_keywords"]).split(";")
    keyword_match = all(k.strip().lower() in answer for k in keywords)

    rows.append({"question": r["question"], "answer": out["answer"],
                 "retrieval_hit": retrieval_hit,
                 "keyword_match": keyword_match,
                 "latency": latency})

    # Save after every question, so nothing is lost if it stops
    pd.DataFrame(rows).to_csv(f"results_{label}.csv", index=False)

res = pd.DataFrame(rows)
print(res[["retrieval_hit", "keyword_match", "latency"]].mean())