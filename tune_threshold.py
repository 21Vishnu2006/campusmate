from retriever import retrieve

# EDIT: 5 questions your documents CAN answer
in_scope = [
    "What is the minimum attendance required?",
    "What is the arrear rule?",
    "How is CGPA calculated?",
    "What are the exam fee deadlines?",
    "What is the procedure for revaluation?",
]

# 5 questions your documents CANNOT answer
out_of_scope = [
    "Who won the cricket world cup?",
    "What is the capital of France?",
    "How do I bake a chocolate cake?",
    "Who is the president of the USA?",
    "What is the price of gold today?",
]


def top_score(q):
    chunks = retrieve(q)
    return chunks[0]["score"] if chunks else 0.0


print("=== IN SCOPE ===")
in_scores = []
for q in in_scope:
    s = top_score(q)
    in_scores.append(s)
    print(f"{s:.3f}  {q}")

print("\n=== OUT OF SCOPE ===")
out_scores = []
for q in out_of_scope:
    s = top_score(q)
    out_scores.append(s)
    print(f"{s:.3f}  {q}")

print(f"\nLowest in-scope score:   {min(in_scores):.3f}")
print(f"Highest out-of-scope score: {max(out_scores):.3f}")
print(f"Suggested MIN_SCORE (midpoint): {(min(in_scores) + max(out_scores)) / 2:.3f}")