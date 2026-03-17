# Dockerfile
FROM python:3.12-slim

# Evita que Python escriba archivos .pyc y use buffers
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Copiamos solo los ficheros de dependencias para aprovechar la cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código fuente
COPY . .

# Exponer puerto (el mismo que usamos en docker‑compose)
EXPOSE 8000

# Comando por defecto
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
