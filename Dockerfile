# 1. Use official Python base image
FROM python:3.12-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Install system deps (netcat for wait-for-db)
RUN apt-get update && apt-get install -y netcat-traditional postgresql-client && rm -rf /var/lib/apt/lists/*


# 4. Copy requirements file first (for caching)
COPY requirements.txt .

# 5. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy rest of the project
COPY . .

# 7. Expose FastAPI default port
EXPOSE 8000

# 8. Default command (can be overridden in docker-compose)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
