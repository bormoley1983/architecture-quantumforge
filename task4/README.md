# Задание 4. RAG-бот

Реализован модуль `rag_bot.py`:

- принимает текстовый запрос;
- преобразует запрос той же моделью Sentence-Transformers;
- выполняет cosine-поиск в FAISS;
- применяет Few-shot-примеры из мира Nova Meridian;
- добавляет в prompt короткую инструкцию для пошагового анализа;
- отбрасывает опасные чанки на pre/post-слоях;
- отвечает `Я не знаю`, если evidence отсутствует или релевантность низкая;
- отправляет полный prompt и безопасный контекст в OpenAI-compatible Chat Completions API;
- проверяет формат ответа и разрешает ссылки только на реально переданные источники.

Настройте провайдера через переменные окружения, секрет не храните в репозитории:

```powershell
$env:OPENAI_API_KEY = "<provider-api-key>"
$env:OPENAI_BASE_URL = "https://api.openai.com/v1"
$env:OPENAI_MODEL = "gpt-4o-mini"
```

Для локального OpenAI-compatible сервера укажите его base URL и имя установленной модели, например `http://localhost:11434/v1` для Ollama. Ошибка конфигурации или провайдера возвращается явно; бот не подменяет сбой LLM extractive-ответом.

Консольный интерфейс:

```bash
python task4/rag_bot.py
```

REST API:

```bash
uvicorn task4.rag_bot:app --host 0.0.0.0 --port 8000
curl -X POST http://localhost:8000/ask -H "Content-Type: application/json" -d "{\"query\":\"Кто тренирует Tarin Vale?\"}"
```
