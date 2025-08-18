import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from datetime import datetime
import os
import glob

def run_bronze_etl(data_extracao, site):
    pasta_bronze = "../../data/extract"
    padrao_arquivos = os.path.join(pasta_bronze, "noticias_gov_*.parquet")

    arquivos_para_remover = glob.glob(padrao_arquivos)
    for arquivo in arquivos_para_remover:
        try:
            os.remove(arquivo)
            print(f"Removido: {arquivo}")
        except Exception as e:
            print(f"Erro ao remover {arquivo}: {e}")
    
    # Configurações
    source = site #"https://paraiba.pb.gov.br/noticias"
    dados = []
    start = 0
    limite_por_pagina = 30

    # converte para datetime
    data_limite_dt = datetime.strptime(data_extracao, "%Y-%m-%d")
    # formata no padrão YYYYMMDD
    data_formatada = data_limite_dt.strftime("%Y%m%d")  # ex: '20250701'
    # formata no padrão dd/mm/YYYY
    data_limite = data_limite_dt.strftime("%d/%m/%Y")  # ex: '01/07/2025'
    paginas_falhas = []
    df = []
    while True:
        url = f"{site}?b_start:int={start}"
        print(f"\n🔍 Acessando: {url}")

        # --- Tentativas de requisição HTTP com tolerância a falhas ---
        tentativas = 0
        sucesso = False
        while tentativas < 3:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    sucesso = True
                    break
                else:
                    print(f"⚠️ Erro HTTP {response.status_code}, tentativa {tentativas+1}/3")
            except requests.exceptions.RequestException as e:
                print(f"⚠️ Erro na requisição: {e}, tentativa {tentativas+1}/3")
            tentativas += 1
            time.sleep(2)

        if not sucesso:
            print(f"❌ Não foi possível acessar a página {url} após 3 tentativas.")
            paginas_falhas.append(url)
            start += limite_por_pagina
            continue
        # ---------------------------------------------------------------

        soup = BeautifulSoup(response.text, "html.parser")
        blocos = soup.find_all("article", class_="tileItem")

        if not blocos:
            print(f"⚠️ Página sem blocos de notícia. Pulando...")
            start += limite_por_pagina
            continue

        parar = False

        for bloco in blocos:
            link_tag = bloco.find("a", class_="summary url")
            titulo = link_tag.get_text(strip=True) if link_tag else ""
            link = link_tag["href"] if link_tag else ""

            data, hora = "", ""
            spans = bloco.find_all("span", class_="summary-view-icon")
            for span in spans:
                i_tag = span.find("i")
                if i_tag:
                    classes = i_tag.get("class", [])
                    if "icon-day" in classes:
                        data = span.get_text(strip=True).replace(i_tag.get_text(strip=True), "").strip()
                    elif "icon-hour" in classes:
                        hora = span.get_text(strip=True).replace(i_tag.get_text(strip=True), "").strip()

            # Verifica a data da notícia e interrompe se atingiu o limite
            if data:
                try:
                    data_noticia = datetime.strptime(data, "%d/%m/%Y")
                    if data_noticia < data_limite_dt:
                        print(f"🛑 Notícia de {data_noticia.strftime('%d/%m/%Y')} anterior ao limite. Parando a extração.")
                        parar = True
                        break
                except:
                    print(f"⚠️ Data inválida: {data}")
                    continue

            tags = [bloco.get_text(strip=True) for bloco in bloco.find_all("a", class_="link-category")]
            tags_str = ", ".join(tags)

            dados.append({
                "Título": titulo,
                "Link": link,
                "Data": data,
                "Hora": hora,
                "Tags": tags_str,
                "Source": source
            })

        if parar:
            break

        start += limite_por_pagina
        time.sleep(2)

    # Criação do DataFrame
    df = pd.DataFrame(dados)
    print(f"\n✅ Total de notícias extraídas: {len(df)}")
    print(f"❌ Páginas com falha de acesso: {len(paginas_falhas)}")
    for url in paginas_falhas:
        print(f"   - {url}")

    output_path = f"../data/extract/noticias_gov_{data_formatada}.parquet"

    # Se o arquivo já existir, remove
    if os.path.exists(output_path):
        os.remove(output_path)

    # Salva Parquet
    df.to_parquet(output_path, index=False, engine="pyarrow")
    print(f"Arquivo salvo em: {output_path}")