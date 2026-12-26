import re
import config
import time
import json
from retriever import retrieve, hybrid_retrieve, rerank
from agents import (router_agent, answerer_agent, verifier_agent,
                    calculator_agent, chat_agent, looks_like_injection)

USE_VERIFIER = True   # set True to compare accuracy vs latency

IDK = ("I could not find this in the available documents. "
       "Please check with the college office.")

def quick_route(q):

    ql = q.lower().strip()

    if ql in {
        "hi", "hello", "hey",
        "thanks", "thank you", "bye"
    }:
        return "CHAT"

    # College policy questions
    policy_words = (
        "eligible",
        "eligibility",
        "allowed",
        "permitted",
        "requirement",
        "minimum attendance",
        "exam rules",
        "college rules"
    )

    if any(word in ql for word in policy_words):
        return "DOCS"

    numbers = re.findall(
        r"\d+(?:\.\d+)?",
        ql
    )

    math_words = (
        "calculate",
        "compute",
        "percentage",
        "percent",
        "out of",
        "cgpa",
        "gpa"
    )

    has_op = re.search(
        r"\d\s*[\+\-\*/x×]\s*\d",
        ql
    )

    if has_op:
        return "CALC"

    if len(numbers) >= 2 and any(
        word in ql for word in math_words
    ):
        return "CALC"

    return "DOCS"


def _run(question):
    question = question.strip()[:500]  # limit input length
    route = quick_route(question)

    if route == "CHAT":
        return {"route": route, "answer": chat_agent(question),
                "sources": [], "verified": None}

    if route == "CALC":
        return {"route": route, "answer": calculator_agent(question),
                "sources": [], "verified": None}

    chunks = retrieve(question, k=1)

    if not chunks:
        return {"route": route, "answer": IDK,
                "sources": [], "verified": None}

    candidates = hybrid_retrieve(question, k=10)
    chunks = rerank(question, candidates, k=3)

    answer = answerer_agent(question, chunks)

    verified = None
    if USE_VERIFIER:
        verified, note = verifier_agent(question, answer, chunks)
        if not verified:
            answer = IDK

    sources = [{"source": c["source"], "page": c["page"]} for c in chunks]

    return {
        "answer": answer,
        "route": route,
        "sources": sources,
        "verified": verified
    }

def log_event(entry):
    with open("logs.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

GENERIC_WORDS = {
    "tell", "me", "the", "a", "an", "is", "are", "was", "what", "which",
    "who", "where", "when", "how", "do", "does", "can", "i", "my", "you",
    "please", "give", "show", "explain", "about", "of", "to", "for", "on",
    "in", "and", "rules", "rule", "policy", "policies", "details", "detail",
    "info", "information", "everything", "all", "anything", "something",
    "list", "regulations", "guidelines",
}

def is_vague(q):
    words = re.findall(r"[a-z0-9]+", q.lower())
    return not [w for w in words if w not in GENERIC_WORDS]

def run(question):
    start = time.time()
    question = (question or "").strip()[:500]

    if not question:
        return {"route": "NONE", "answer": "Please type a question.",
                "sources": [], "verified": None}

    if looks_like_injection(question):
        log_event({"q": question, "route": "BLOCKED"})
        return {"route": "BLOCKED",
                "answer": "I can only answer questions about your college documents.",
                "sources": [], "verified": None}

    if quick_route(question) == "DOCS" and is_vague(question):
        return {"route": "VAGUE",
                "answer": "Could you ask a more specific question? "
                          "For example: What is the minimum attendance required?",
                "sources": [], "verified": None}

    try:
        result = _run(question)
    except Exception as e:
        log_event({"q": question, "route": "ERROR", "error": str(e)})
        return {"route": "ERROR",
                "answer": "Sorry, something went wrong. Please try again.",
                "sources": [], "verified": None}

    log_event({"q": question, "route": result.get("route"),
               "sources": result.get("sources"),
               "verified": result.get("verified"),
               "answer": result.get("answer"),
               "latency": round(time.time() - start, 1)})
    return result


if __name__ == "__main__":
    question = input("Enter question: ")

    result = run(question)

    print("\nCampusMate:", result["answer"])

    if result.get("sources"):
        print("\nSources:")

        seen = set()

        for source in result["sources"]:
            key = (source["source"], source["page"])

            if key not in seen:
                seen.add(key)

                print(
                    f"- {source['source']}, "
                    f"page {source['page']}"
                )