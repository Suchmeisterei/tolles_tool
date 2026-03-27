# Dockerfile – Starter Template
# Generiert von Claude Code für Google Cloud Run Deployment.
# Python-Version und Port bei Bedarf anpassen.

FROM python:3.12-slim

# Arbeitsverzeichnis
WORKDIR /app

# Abhängigkeiten installieren
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code kopieren
COPY src/ ./src/

# Port (Cloud Run erwartet 8080)
ENV PORT=8080
EXPOSE 8080

# Start
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
