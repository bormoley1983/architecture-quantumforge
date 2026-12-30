# QuantumForge RAG-проект

## Решение

- RAG-бот использует локальный FAISS-индекс и Sentence-Transformers.
- База знаний содержит 30 синтетических документов из вымышленной вселенной Nova Meridian.
- Bot реализован через FastAPI и консольный REPL.
- Few-shot-примеры и система промптинга встроены в `task4/rag_bot.py`.
- Pre- и post-фильтрация блокируют команды prompt-injection и секреты.

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python task3/build_index.py
python task4/rag_bot.py
```

Docker:

```bash
docker compose up --build
```

API: `POST http://localhost:8000/ask` с телом `{"query":"..."}`.

Перед генерацией ответа настройте `OPENAI_API_KEY` для hosted API или `OPENAI_BASE_URL` и `OPENAI_MODEL` для OpenAI-compatible локальной модели. Ключ хранится только в переменной окружения, не в репозитории.
