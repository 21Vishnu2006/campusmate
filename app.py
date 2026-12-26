import json
import os
import streamlit as st
from pypdf import PdfReader
from agents import answerer_agent
from agents import looks_like_injection
from orchestrator import run, is_vague, log_event
from retriever import _db  # same database the chatbot searches
from agents import rewrite_agent

HISTORY_FILE = "chat_history.json"
GREETINGS = {"hi", "hii", "hello", "hey", "good morning",
             "good afternoon", "good evening", "vanakkam"}
THANKS = {"thanks", "thank you", "bye", "goodbye"}
AVATARS = {"user": "🙂", "assistant": "🤖"}


def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            pass
    return []


def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(st.session_state.messages, f, ensure_ascii=False, indent=2)


def add_pdf(file):
    """Read a PDF, cut it into pieces and add them to the database."""
    texts, metadatas = [], []
    for page_no, page in enumerate(PdfReader(file).pages, start=1):
        text = (page.extract_text() or "").strip()
        for start in range(0, len(text), 650):
            texts.append(text[start:start + 800])
            metadatas.append({"source": file.name, "page": page_no})
    if not texts:
        return 0
    # Remove the old copy, so the same file is not stored twice
    old_ids = _db.get(where={"source": file.name})["ids"]
    if old_ids:
        _db.delete(ids=old_ids)
    _db.add_texts(texts, metadatas=metadatas)
    return len(texts)


def show_sources(sources):
    if sources:
        with st.expander("📄 Sources"):
            seen = set()
            for s in sources:
                key = (s["source"], s["page"])
                if key not in seen:
                    seen.add(key)
                    st.write(f'{s["source"]}, page {s["page"]}')


def answer_from_pdf(question, name):
    """Answer using only one PDF, without the router, score limit or checker."""
    docs = _db.similarity_search(question, k=3, filter={"source": name})
   
    if looks_like_injection(question):
        log_event({"q": question, "route": "BLOCKED", "pdf": name})
        return "I can only answer questions about your documents.", []
    if is_vague(question):
        return ("Could you ask a more specific question? "
                "For example: What is the minimum attendance required?"), []
    if not docs:
        return "⚠️ This PDF is not in the database. Upload it again.", []
    chunks = [{"text": d.page_content, "source": d.metadata["source"],
               "page": d.metadata["page"]} for d in docs]
    answer = answerer_agent(question, chunks)
    if "could not find" in answer.lower():
        # The small model gave up, so show the closest text from the PDF
        best = chunks[0]
        answer = (f"Closest text in the PDF (page {best['page']}):\n\n"
                  + best["text"])
    log_event({"q": question, "route": "PDF", "pdf": name,
               "sources": [{"source": c["source"], "page": c["page"]} for c in chunks],
               "answer": answer})
    return "📄 " + answer, chunks


def get_reply(question, pdf=None):
    word = question.lower().strip(" !.?,")
    if word in GREETINGS:
        return "👋 Hello! I'm CampusMate. Ask me about question.", []
    if word in THANKS:
        return "😊 You're welcome. All the best!", []
    if pdf:
        return answer_from_pdf(question, pdf)
    previous = ""
    for m in st.session_state.messages:
        if m.get("role") == "user" and m.get("content") != question:
            previous = m.get("content", "")
    out = run(rewrite_agent(question, previous))
    answer = out["answer"]
    if answer.startswith("I could not find"):
        return "🔍 " + answer, []
    return " " + answer, out["sources"]


st.set_page_config(page_title="CampusMate", page_icon="🎓")
st.title("🎓 CampusMate")
st.caption("Ask about college rules and notices. "
           "Answers come from sample (demo) and uploaded documents.")

if "messages" not in st.session_state:
    st.session_state.messages = load_history()

clicked = None
with st.sidebar:
    st.subheader("📤 Add a PDF")
    file = st.file_uploader("Choose a PDF", type="pdf")
    added = st.session_state.setdefault("added", set())
    if file and file.file_id not in added:  # add it as soon as it is chosen
        try:
            with st.spinner("Reading the PDF..."):
                count = add_pdf(file)
            if count:
                added.add(file.file_id)
                st.session_state.answer_from = file.name
                st.success(f"Added {file.name} ({count} pieces)")
            else:
                st.warning("No text found. It may be a scanned PDF.")
        except Exception as e:
            st.error("Could not add this PDF.")
            print("ERROR:", e)

    names = sorted({m["source"] for m in _db.get()["metadatas"]})
    choice = st.selectbox("Answer from", ["All documents"] + names,
                          key="answer_from")

    st.subheader("💡 Try a question")
    for example in ["What is the minimum attendance required?",
                    "How early should I reach the exam hall?"]:
        if st.button(example):
            clicked = example

    st.subheader("🕘 History")
    if st.button("🗑️ Clear history"):
        st.session_state.messages = []
        save_history()
    st.download_button(
        "⬇️ Download chat",
        "\n\n".join(f'{m["role"]}: {m["content"]}'
                    for m in st.session_state.messages),
        file_name="campusmate_chat.txt")

if not st.session_state.messages:
    st.info("👋 Hello! Type your question below to start.")

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar=AVATARS[m["role"]]):
        st.markdown(m["content"])
        show_sources(m.get("sources"))

typed = st.chat_input("Type your question")
q = typed or clicked

if q:
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(q)

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        sources = []
        try:
            with st.spinner("Thinking..."):
                # Example buttons always search all documents
                pdf = choice if typed and choice != "All documents" else None
                answer_text, sources = get_reply(q, pdf)
            st.markdown(answer_text)
            show_sources(sources)
        except Exception as e:
            answer_text = "⚠️ Something went wrong. Please try again."
            st.error(answer_text)
            print("ERROR:", e)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer_text, "sources": sources})
    save_history()