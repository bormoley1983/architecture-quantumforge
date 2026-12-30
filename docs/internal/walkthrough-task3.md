# Walkthrough — Задание 3

## Анализ задачи

Нужен локальный индекс без разрыва между моделью индексации и запросом. Выбрана Sentence-Transformers-модель с нормализованными векторами и FAISS `IndexFlatIP`.

## Процесс

1. Содержимое документов разбито по границам предложений на логические чанки от 100 до 300 слов.
2. Для каждого чанка сохранены id, source, title и position.
3. Векторы размерности 384 сохранены в FAISS.
4. Метаданные сохранены в JSON.
5. Злоумышленный текст включён в индекс для последующей проверки фильтра.

## Проверка

После обновления корпуса проверены word count в метаданных: все 30 доверенных чанков содержат 100..300 слов. Для запроса `Who trains Tarin Vale?` индекс возвращает статью Iven Morcal с фактом `Iven Morcal trains Tarin Vale`.

## Артефакты

- Скрипт: [task3/build_index.py](../../task3/build_index.py)
- Индекс: [task3/index](../../task3/index)
- Пример: [task3/search_example.py](../../task3/search_example.py)
- Проверка размеров и retrieval-факта: [task3/index/index_validation.json](../../task3/index/index_validation.json)
