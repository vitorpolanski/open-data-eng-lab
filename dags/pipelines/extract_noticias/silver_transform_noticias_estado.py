import pandas as pd
from datetime import datetime
import os

def run_silver_etl(data_extracao):
    data_formatada = datetime.strptime(data_extracao, "%Y-%m-%d").strftime("%Y%m%d")

    bronze_path = f"../../data/extract/noticias_gov_{data_formatada}.parquet"
    silver_path = f"../../data/transform/noticias_gov_silver.parquet"
    os.makedirs(os.path.dirname(silver_path), exist_ok=True)

    # Lê dados bronze
    df_bronze = pd.read_parquet(bronze_path, engine="pyarrow")

    # Tenta ler dados silver acumulados existentes
    if os.path.exists(silver_path):
        df_silver = pd.read_parquet(silver_path, engine="pyarrow")
    else:
        # Se não existir, inicia vazio
        df_silver = pd.DataFrame()

    # Concatena bronze com silver acumulado
    df_concat = pd.concat([df_silver, df_bronze], ignore_index=True)

    # Remove duplicados pelo campo Link, mantendo o último (para pegar versão mais recente)
    df_concat = df_concat.drop_duplicates(subset=["Link"], keep="last")

    # Transformações Silver
    # Converte Data para datetime
    df_concat["Data"] = pd.to_datetime(df_concat["Data"], format="%d/%m/%Y", errors="coerce")

    # Converte Hora para datetime.time
    df_concat["Hora"] = pd.to_datetime(df_concat["Hora"], format="%H:%M", errors="coerce").dt.time

    # Converte Tags de string para lista
    if "Tags" in df_concat.columns:
        df_concat["Tags"] = df_concat["Tags"].apply(lambda x: [t.strip() for t in x.split(",")] if pd.notna(x) else [])

    # Remove linhas inválidas
    df_concat = df_concat.dropna(subset=["Data", "Link"])

    # Ajusta tipos
    df_concat = df_concat.astype({
        "Título": "string",
        "Link": "string",
        "Source": "string"
    })

    # Salva o parquet acumulado atualizado
    df_concat.to_parquet(silver_path, index=False, engine="pyarrow")
    print(f"Camada Silver salva em: {silver_path}")

    return silver_path
