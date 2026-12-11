from retriever import retrieve

for r in retrieve("What is the attendance requirement?"):
    print(round(r["score"], 2), r["source"], "page", r["page"])
    print(r["text"][:200])
    print("---")