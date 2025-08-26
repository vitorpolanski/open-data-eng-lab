import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os

def run_gold_etl():
    # Caminho do arquivo silver acumulado
    silver_path = "../../data/transform/noticias_gov_silver.parquet"
    
    if not os.path.exists(silver_path):
        raise FileNotFoundError(f"Arquivo silver não encontrado: {silver_path}")
    
    # Lê o dataframe da camada silver
    df = pd.read_parquet(silver_path, engine="pyarrow")
    
    # Conecta ao Google Sheets
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    credenciais = ServiceAccountCredentials.from_json_keyfile_name(
        "../secrets/tb-noticias-319faf9763e0.json",
        scope
    )
    client = gspread.authorize(credenciais)

    # Abre a planilha e limpa o conteúdo anterior
    nome_planilha = "tb_noticias"
    sheet = client.open(nome_planilha).sheet1
    sheet.clear()

    # Atualiza com os dados
    sheet.update([df.columns.values.tolist()] + df.values.tolist())

    return print("✅ Dados atualizados com sucesso no Google Sheets!")
