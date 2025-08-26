
---

# 📊 Open Data Engineering Lab 🎲 

Este repositório é um **laboratório de projetos open source de Engenharia de Dados**, desenvolvido para estudos, testes e construção de portfólio.
A ideia é reunir diferentes pipelines e soluções utilizando ferramentas amplamente adotadas na área, como **Apache Airflow, Docker, PySpark, APIs e bancos de dados**.

---

## 🚀 Objetivos

* Criar e orquestrar pipelines de dados com **Airflow**.
* Praticar boas práticas de **ETL/ELT**, organização de camadas (bronze, silver, gold) e versionamento.
* Explorar ferramentas open source do ecossistema de dados.
* Documentar cada projeto para servir de guia de estudo.

---

## 📂 Estrutura do Repositório

<!-- ```
data_engineer_open_source/
│
├── airflow/                  # Infraestrutura base (Airflow + Docker)
│   ├── dags/                 # Diretório principal de DAGs
│   │   ├── projeto_noticias/ # Extração de notícias do governo da Paraíba
│   │   ├── projeto_ecommerce/# Pipelines sobre e-commerce (Olist dataset)
│   │   └── ...
│   └── docker-compose.yml    # Configuração do Airflow com Docker
│
├── docs/                     # Documentação extra de cada projeto
└── README.md                 # Este arquivo
```

Cada pasta dentro de `dags/` representa um **projeto independente**, mas todos compartilham a mesma infraestrutura do Airflow.

--- -->

## 🛠️ Tecnologias utilizadas

* [Apache Airflow](https://airflow.apache.org/) – Orquestração de pipelines
* [Docker](https://www.docker.com/) – Contêineres e ambiente isolado
* [PySpark](https://spark.apache.org/) – Processamento distribuído (em alguns projetos)
* [Pandas](https://pandas.pydata.org/) – Manipulação de dados
* [BeautifulSoup / Requests](https://pypi.org/project/beautifulsoup4/) – Web scraping
* Bancos de dados relacionais e NoSQL (quando aplicável)

---

## ▶️ Como rodar localmente

Pré-requisitos:

* [Docker](https://docs.docker.com/get-docker/) instalado
* [Docker Compose](https://docs.docker.com/compose/) instalado

Passos:

```bash
# Clonar este repositório
git clone https://github.com/vitorpolanski/open-data-engineering-lab
cd open-data-engineering-lab/airflow

# Subir o ambiente do Airflow
docker-compose up -d
```

O Airflow estará disponível em: [http://localhost:8080](http://localhost:8080)

Usuário padrão: `airflow`
Senha: `airflow`

---

## 📌 Projetos incluídos

* **📑 Projeto Notícias** → Pipeline que extrai notícias do site oficial do governo da Paraíba.
<!-- * **🛒 Projeto E-commerce (Olist)** → Pipeline de análise de comportamento de clientes usando dataset público. -->
* *(em construção… novos projetos virão em breve!)*

---

## 🤝 Contribuições

Este é um repositório aberto para estudos.
Sugestões e melhorias são bem-vindas via **Pull Requests** ou **Issues**.

---

## 👨‍💻 Autor

**Vitor Polanski** – [LinkedIn](https://www.linkedin.com/in/vitorpolanski/) | [GitHub](https://github.com/vitorpolanski)

---