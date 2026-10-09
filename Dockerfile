#imagem base:
FROM python:3.11-slim

#instala dependencias que precisa fora do python
RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr \
    tesseract-ocr-por \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

#cria a pasta /app que vai ser trabalhada dentro do container
WORKDIR /app

#copia o arquivo requirements.txt para dentro do container e instala, depois ele passa o RUN e segue instalando o resto necessário
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copia o resto do projeto para dentro da imagem
COPY . .


EXPOSE 8000

#comando que roda quando o container é iniciado, nesse caso ele vai rodar o uvicorn que é o servidor do fastapi
CMD ["uvicorn", "interface.api:app", "--host", "0.0.0.0", "--port", "8000"]