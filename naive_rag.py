from retriever import retrieve
from llm import ask_llm

SYSTEM = ("Answer the question using only the context. "
          "If the answer is not in the context, say you don't know.")


def naive_answer(question):
    chunks = retrieve(question)
    context = "\n\n".join(c["text"] for c in chunks)
    return ask_llm(SYSTEM, "CONTEXT:\n" + context + "\n\nQUESTION: " + question)


if __name__ == "__main__":
    while True:
        q = input("You: ")
        if q.lower() in ("exit", "quit"):
            break
        print("\nCampusMate:", naive_answer(q), "\n")