# 1. Usamos una imagen oficial de Python ligera
FROM python:3.11-slim

# 2. Evita que Python escriba archivos .pyc en el disco y asegura que los logs salgan directo
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Establecemos la carpeta de trabajo dentro del contenedor
WORKDIR /app

# 4. Copiamos el archivo de requerimientos e instalamos las dependencias
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiamos todo el código de nuestro proyecto al contenedor
COPY . /app/

# 6. Exponemos el puerto 8000 que usa Django
EXPOSE 8000

# 7. Comando para arrancar la aplicación
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]