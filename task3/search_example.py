import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
INDEX_DIR = ROOT / "task3" / "index"


def search(query: str, k: int = 3):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    index = faiss.read_index(str(INDEX_DIR / "faiss.index"))
    metadata = json.loads((INDEX_DIR / "metadata.json").read_text(encoding="utf-8"))
    query_vector = model.encode([query], normalize_embeddings=True)
    scores, positions = index.search(np.asarray(query_vector, dtype="float32"), k)
    return [
        {"score": round(float(score), 4), **metadata[position]}
        for score, position in zip(scores[0], positions[0])
        if position >= 0
    ]


if __name__ == "__main__":
    print(json.dumps(search("What planet is Xarn Velgor connected to?", 3), ensure_ascii=False, indent=2))
