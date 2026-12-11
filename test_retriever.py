from retriever import retrieve

questions = [
    "What is the minimum attendance required?",
    "What happens if attendance is below the limit?",
    "What are the exam rules about mobile phones?",
    "What is the passing mark?",
    "What are the placement eligibility criteria?",
    "What is the syllabus for Data Structures?",
    "Who teaches on Monday first period?",
    "How many credits are needed to graduate?",
    "What is the revaluation process?",
    "Who won the cricket world cup?",
]

for q in questions:
    print("\n" + "=" * 60)
    print("QUESTION:", q)
    for r in retrieve(q):
        print(round(r["score"], 2), r["source"], "page", r["page"])
        print(r["text"][:200].replace("\n", " "))
        print("---")