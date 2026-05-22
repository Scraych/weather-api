FROM python:3.11-slim

WORKDIR /app

# Кешируем установку зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Запуск от непривилегированного пользователя (security best practice)
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

# Точка входа строго по требованию: main.py
CMD ["python", "main.py"]