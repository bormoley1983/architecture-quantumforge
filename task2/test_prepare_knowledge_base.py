import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from task2.prepare_knowledge_base import OUT, SOURCE_DIR, TERMS, replace_terms


def test_replacement_is_case_insensitive_and_prefers_full_names():
    assert replace_terms("DARTH VADER met Anakin Skywalker") == "Xarn Velgor met Draven Vale"


def test_corpus_has_30_transformed_articles_of_at_least_100_words():
    articles = list(OUT.glob("*.md"))
    assert len(articles) == 30
    for article in articles:
        text = article.read_text(encoding="utf-8")
        assert len(text.split()) >= 100
        assert not any(
            re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.I)
            for term in TERMS
        )
        assert (SOURCE_DIR / article.name).exists()
