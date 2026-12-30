# QuantumForge RAG Knowledge Bot

Учебный RAG-проект для QuantumForge Software: исследование стека, подготовка уникальной базы знаний, FAISS-индексация, реализация бота и проверка защиты от prompt-injection.

## Быстрый запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python task3/build_index.py
python task4/rag_bot.py
```

Перед вопросами настройте `OPENAI_API_KEY` либо `OPENAI_BASE_URL`/`OPENAI_MODEL` для OpenAI-compatible локальной модели; подробности — в [task4/README.md](task4/README.md).

Через Docker:

```bash
docker compose up --build
```

## Решения

| Задание | Описание решения | Результат |
|---|---|---|
| [Задание 1](docs/internal/walkthrough-task1.md) | Сравнение LLM, embeddings и векторных БД; выбор конфигурации сервера | [Отчёт](task1/report.md) |
| [Задание 2](docs/internal/walkthrough-task2.md) | Преобразование 30 source-карточек с применением словаря замен | [Исходники](task2/source_articles), [база знаний](task2/knowledge_base), [термины](task2/terms_map.json) |
| [Задание 3](docs/internal/walkthrough-task3.md) | Построение FAISS-индекса с чанками 100–300 слов и проверкой retrieval | [Индекс и валидация](task3/index), [сборка](task3/build_index.py) |
| [Задание 4](docs/internal/walkthrough-task4.md) | RAG-пайплайн с Few-shot, приватным reasoning и настраиваемым LLM API | [RAG-бот](task4/rag_bot.py), [описание и настройка](task4/README.md) |
| [Задание 5](docs/internal/walkthrough-task5.md) | Prompt-injection демонстрация и post-фильтрация | [Лог](task5/demo_log.txt), [результаты](task5/demo_results.json), [скриншоты](task5/screenshots) |

## Walkthrough

- [Walkthrough Task 1](docs/internal/walkthrough-task1.md)
- [Walkthrough Task 2](docs/internal/walkthrough-task2.md)
- [Walkthrough Task 3](docs/internal/walkthrough-task3.md)
- [Walkthrough Task 4](docs/internal/walkthrough-task4.md)
- [Walkthrough Task 5](docs/internal/walkthrough-task5.md)

## Структура

- `task1/` — инфраструктурный отчёт.
- `task2/` — генератор и уникальная база знаний.
- `task3/` — индекс и метаданные FAISS.
- `task4/` — RAG-модуль и интерфейсы.
- `task5/` — злонамеренный документ, тесты и демонстрация.