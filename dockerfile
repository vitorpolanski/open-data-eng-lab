FROM apache/airflow:3.0.2-python3.11

# Define o diretório de trabalho
WORKDIR /opt/airflow

# Copia o arquivo requirements.txt para o WORKDIR
COPY requirements.txt .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt