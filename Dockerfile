FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY task2 ./task2
COPY task3 ./task3
COPY task4 ./task4
COPY task5 ./task5

EXPOSE 8000
CMD ["uvicorn", "task4.rag_bot:app", "--host", "0.0.0.0", "--port", "8000"]
