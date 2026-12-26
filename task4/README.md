# Задание 4. RAG-бот

Реализован модуль `rag_bot.py`:

- принимает текстовый запрос;
- преобразует запрос той же моделью Sentence-Transformers;
- выполняет cosine-поиск в FAISS;
- применяет Few-shot-примеры из мира Nova Meridian;
- добавляет в prompt короткую инструкцию для пошагового анализа;
- отбрасывает опасные чанки на pre/post-слоях;
- отвечает `Я не знаю`, если evidence отсутствует или релевантность низкая;
- выдаёт источники.

Консольный интерфейс:

```bash
python task4/rag_bot.py
```

REST API:

```bash
uvicorn task4.rag_bot:app --host 0.0.0.0 --port 8000
curl -X POST http://localhost:8000/ask -H "Content-Type: application/json" -d "{\"query\":\"Кто тренирует Tarin Vale?\"}"
```
