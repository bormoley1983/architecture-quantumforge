import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from task3.search_example import search

INDEX_DIR = ROOT / "task3" / "index"


def main():
    metadata = json.loads((INDEX_DIR / "metadata.json").read_text(encoding="utf-8"))
    core = [chunk for chunk in metadata if not chunk.get("untrusted", False)]
    sizes = [chunk["word_count"] for chunk in core]
    invalid = [chunk for chunk in core if not 100 <= chunk["word_count"] <= 300]
    if invalid:
        raise ValueError(f"{len(invalid)} trusted chunks fall outside 100..300 words")

    query = "Who trains Tarin Vale?"
    hits = search(query, 3)
    if not hits or hits[0]["source"] != "task2/knowledge_base/tarin_vale.md":
        raise AssertionError("The updated index did not retrieve the article containing the training fact")
    if "Iven Morcal trains Tarin Vale" not in hits[0]["text"]:
        raise AssertionError("The top result does not contain the expected updated fact")

    report = {
        "trusted_documents": len({chunk["source"] for chunk in core}),
        "trusted_chunks": len(core),
        "min_words": min(sizes),
        "max_words": max(sizes),
        "invalid_chunks": 0,
        "query": query,
        "top_hit": {
            "id": hits[0]["id"],
            "source": hits[0]["source"],
            "score": hits[0]["score"],
            "word_count": hits[0]["word_count"],
            "fact": "Iven Morcal trains Tarin Vale.",
            "matched_excerpt": hits[0]["text"][:300],
        },
    }
    (INDEX_DIR / "index_validation.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
