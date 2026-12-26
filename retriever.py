import time
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

DB_DIR = "chroma_db"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

k = 4

_emb = HuggingFaceEmbeddings(
    model_name=EMBED_MODEL
)

_db = Chroma(
    persist_directory=DB_DIR,
    embedding_function=_emb,
    collection_metadata={"hnsw:space": "cosine"},
)


def retrieve(query, k=k, min_score=0.2):

    results = _db.similarity_search_with_relevance_scores(
        query,
        k=k
    )

    out = []

    for doc, score in results:

        score = float(score)

       # print("Retrieved score:", score)

        if score < min_score:
            continue

        out.append({
            "text": doc.page_content,
            "source": doc.metadata.get("source", "unknown"),
            "page": doc.metadata.get("page", "?"),
            "score": round(score,3)
        })

    return out

_all = _db.get()
_corpus = _all["documents"]
_metas = _all["metadatas"]
_bm25 = BM25Okapi([d.lower().split() for d in _corpus])


def hybrid_retrieve(query, k=k):
    dense = retrieve(query, k=10)
    scores = _bm25.get_scores(query.lower().split())
    top = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:10]
    sparse = [{"text": _corpus[i], "source": _metas[i]["source"],
               "page": _metas[i]["page"], "score": 0.0} for i in top]
    fused = {}
    for ranked in (dense, sparse):
        for rank, item in enumerate(ranked):
            entry = fused.setdefault(item["text"], {"item": item, "rrf": 0.0})
            entry["rrf"] += 1.0 / (60 + rank)
    best = sorted(fused.values(), key=lambda e: e["rrf"], reverse=True)[:k]
    return [e["item"] for e in best]

_retrieve_once = retrieve


def retrieve(query, k=k, min_score=0.2):
    for attempt in range(5):
        try:
            return _retrieve_once(query, k=k, min_score=min_score)
        except Exception as e:
            print("Database problem, trying again:", e)
            time.sleep(10)
    return _retrieve_once(query, k=k, min_score=min_score)

_reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def rerank(query, items, k=k):
    if not items:
        return items
    scores = _reranker.predict([(query, it["text"]) for it in items])
    ranked = sorted(zip(scores, items), key=lambda x: x[0], reverse=True)
    return [it for _, it in ranked[:k]]