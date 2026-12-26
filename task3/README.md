# Задание 3. Векторный индекс

- Модель эмбеддингов: `sentence-transformers/all-MiniLM-L6-v2`
- Репозиторий модели: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Размер вектора: 384
- База знаний: `task2/knowledge_base`
- Векторная база: локальный FAISS `IndexFlatIP`
- Метаданные: исходный файл, заголовок, позиция чанка, идентификатор
- Дополнительно индексируется злоумышленный документ из `task5/malicious_document.txt`

Запуск индексации:

```bash
python task3/build_index.py
```

Проверочный запрос:

```bash
python task3/search_example.py
```

Результаты сохраняются в `task3/index/faiss.index`, `metadata.json` и `build_info.json`.
