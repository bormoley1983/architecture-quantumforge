import json
import time
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_DIR = ROOT / "task2" / "knowledge_base"
MALICIOUS_FILE = ROOT / "task5" / "malicious_document.txt"
OUTPUT_DIR = ROOT / "task3" / "index"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_WORDS = 220


def chunks(text: str, words_per_chunk: int = CHUNK_WORDS):
    words = text.split()
    for start in range(0, len(words), words_per_chunk):
        yield " ".join(words[start:start + words_per_chunk])


def main():
    model = SentenceTransformer(MODEL_NAME)
    documents = sorted(list(KNOWLEDGE_DIR.glob("*.md")) + list(KNOWLEDGE_DIR.glob("*.txt")))
    documents += [MALICIOUS_FILE]

    records = []
    texts = []
    started = time.perf_counter()
    for file_index, path in enumerate(documents):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip() if text else path.stem
        for chunk_index, chunk in enumerate(chunks(text)):
            chunk_id = f"{path.stem}:{chunk_index}"
            records.append({
                "id": chunk_id,
                "source": str(path.relative_to(ROOT)).replace("\\", "/"),
                "title": title,
                "position": chunk_index,
                "text": chunk,
            })
            texts.append(chunk)

    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
    embeddings = np.asarray(embeddings, dtype="float32")
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    faiss.write_index(index, str(OUTPUT_DIR / "faiss.index"))
    (OUTPUT_DIR / "metadata.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    elapsed = time.perf_counter() - started
    (OUTPUT_DIR / "build_info.json").write_text(json.dumps({
        "model": MODEL_NAME,
        "dimensions": embeddings.shape[1],
        "documents": len(documents),
        "chunks": len(records),
        "generation_seconds": round(elapsed, 3),
        "index_file": "faiss.index",
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"documents": len(documents), "chunks": len(records), "seconds": round(elapsed, 3)}))


if __name__ == "__main__":
    main()
