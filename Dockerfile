FROM node:22-bookworm-slim AS ui
WORKDIR /app/frontend
COPY frontend/ .
RUN npm install && npm run build
FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-msa && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend backend
COPY --from=ui /app/frontend/dist frontend/dist
RUN useradd -m appuser
USER appuser
EXPOSE 8000
CMD ["uvicorn","backend.main:app","--host","0.0.0.0","--port","8000","--no-access-log"]
