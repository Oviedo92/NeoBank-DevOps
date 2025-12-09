# Usamos Python ligero
FROM python:3.9-alpine

# Directorio de trabajo
WORKDIR /app

# Copiamos dependencias e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código
COPY . .

# Exponemos puerto
EXPOSE 5000

# Comando de inicio
CMD ["python", "app.py"]
