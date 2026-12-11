from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

DB_DIR = "chroma_db"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # must match ingest.py
TOP_K = 4

_emb = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
_db = Chroma(persist_directory=DB_DIR, embedding_function=_emb)


def retrieve(query, k=TOP_K):
    results = _db.similarity_search_with_score(query, k=k)
    out = []
    for doc, dist in results:
        out.append({
            "text": doc.page_content,
            "source": doc.metadata.get("source", "unknown"),
            "page": doc.metadata.get("page", "?"),
            "score": 1 - dist / 2,  # approx cosine similarity
        })
    return out