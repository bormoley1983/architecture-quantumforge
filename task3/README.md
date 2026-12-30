# Задание 3. Векторный индекс

- Модель эмбеддингов: `sentence-transformers/all-MiniLM-L6-v2`
- Репозиторий модели: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Размер вектора: 384
- База знаний: 30 преобразованных source-карточек из `task2/knowledge_base`
- Векторная база: локальный FAISS `IndexFlatIP`
- Размер чанка: от 100 до 300 слов для каждого документа основной базы; чанки разделяются по границам предложений
- Метаданные: исходный файл, заголовок, позиция, идентификатор, word count и признак untrusted
- Дополнительно индексируется злоумышленный документ из `task5/malicious_document.txt`

Запуск индексации:

```bash
python task3/build_index.py
python task3/validate_index.py
```

Проверочный запрос:

```bash
python task3/search_example.py
```

Результаты сохраняются в `task3/index/faiss.index`, `metadata.json` и `build_info.json`.
Проверка размеров и retrieval-пример находится в `task3/index/index_validation.json`.
