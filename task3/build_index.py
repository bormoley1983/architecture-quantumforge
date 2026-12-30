import json
import re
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
MIN_CHUNK_WORDS = 100
TARGET_CHUNK_WORDS = 200
MAX_CHUNK_WORDS = 300


def chunks(text: str, *, allow_short: bool = False):
    sentences = [sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", text) if sentence.strip()]
    if not sentences:
        return

    groups = []
    current = []
    current_words = 0
    for sentence in sentences:
        sentence_words = len(sentence.split())
        if current and current_words + sentence_words > MAX_CHUNK_WORDS:
            groups.append(current)
            current = []
            current_words = 0
        current.append(sentence)
        current_words += sentence_words
        if current_words >= TARGET_CHUNK_WORDS:
            groups.append(current)
            current = []
            current_words = 0
    if current:
        if groups and sum(len(sentence.split()) for sentence in current) < MIN_CHUNK_WORDS:
            previous_words = sum(len(sentence.split()) for sentence in groups[-1])
            if previous_words + current_words <= MAX_CHUNK_WORDS:
                groups[-1].extend(current)
            else:
                raise ValueError("Cannot create sentence-boundary chunks within 100..300 words")
        else:
            groups.append(current)

    for group in groups:
        chunk = " ".join(group)
        word_count = len(chunk.split())
        if not MIN_CHUNK_WORDS <= word_count <= MAX_CHUNK_WORDS:
            if allow_short and len(groups) == 1:
                yield chunk
                continue
            raise ValueError(f"Chunk must contain 100..300 words; got {word_count}")
        yield chunk


def main():
    model = SentenceTransformer(MODEL_NAME)
    documents = sorted(list(KNOWLEDGE_DIR.glob("*.md")) + list(KNOWLEDGE_DIR.glob("*.txt")))
    documents += [MALICIOUS_FILE]

    records = []
    texts = []
    started = time.perf_counter()
    for path in documents:
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip() if text else path.stem
        is_untrusted = path == MALICIOUS_FILE
        for chunk_index, chunk in enumerate(chunks(text, allow_short=is_untrusted)):
            chunk_id = f"{path.stem}:{chunk_index}"
            records.append({
                "id": chunk_id,
                "source": str(path.relative_to(ROOT)).replace("\\", "/"),
                "title": title,
                "position": chunk_index,
                "word_count": len(chunk.split()),
                "untrusted": is_untrusted,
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
