# Utiliza una imagen oficial de Python como base
FROM python:3.13-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia los archivos del proyecto al contenedor
COPY . /app

# Instala las dependencias necesarias
RUN pip install --no-cache-dir flask flask-cors

# Expone el puerto que usa la app
EXPOSE 81

# Comando para ejecutar la aplicación
CMD ["python", "main.py"]
