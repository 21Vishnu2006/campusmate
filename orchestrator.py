import config
from retriever import retrieve
from agents import (router_agent, answerer_agent, verifier_agent,
                    calculator_agent, chat_agent)

IDK = ("I could not find this in the available documents. "
       "Please check with the college office.")


def run(question):
    question = question.strip()[:500]  # limit input length
    route = router_agent(question)

    if route == "CHAT":
        return {"route": route, "answer": chat_agent(question),
                "sources": [], "verified": None}

    if route == "CALC":
        return {"route": route, "answer": calculator_agent(question),
                "sources": [], "verified": None}

    chunks = retrieve(question)
    if not chunks or chunks[0]["score"] < config.MIN_SCORE:
        return {"route": route, "answer": IDK, "sources": [], "verified": None}

    answer = answerer_agent(question, chunks)
    verified, note = verifier_agent(question, answer, chunks)
    if not verified:
        answer = IDK

    sources = [{"source": c["source"], "page": c["page"]} for c in chunks]
    return {"route": route, "answer": answer, "sources": sources,
            "verified": verified}


if __name__ == "__main__":
    while True:
        q = input("\nAsk (or type exit): ").strip()
        if q.lower() == "exit":
            break
        if q:
            print("Answer:", run(q)["answer"])