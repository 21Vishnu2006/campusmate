import os
os.environ["HF_HUB_OFFLINE"] = "1"
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

DB_DIR = "chroma_db"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # must match ingest.py
k = 4

_emb = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
_db = Chroma(persist_directory=DB_DIR, embedding_function=_emb)


def retrieve(query, k=k):
    results = _db.similarity_search_with_score(query, k=k)
    out = []
    for doc, dist in results:
        score = 1 - dist / 2  # consider fixing this formula
        if score < 0.5:  # <--- Add a threshold here!
            continue
        out.append({
            "text": doc.page_content,
            "source": doc.metadata.get("source", "unknown"),
            "page": doc.metadata.get("page", "?"),
            "score": score,
        })
    return out