# ETL Project API Extract - Bitcoin

Este projeto realiza a extração periódica do preço do Bitcoin via API pública, armazena os dados em banco de dados (TinyDB ou PostgreSQL) e disponibiliza dashboards interativos para visualização dos dados.

## Estrutura do Projeto

```
.
├── app/
│   ├── dashboard_00.py      # Dashboard exemplo (dados fictícios)
│   └── dashboard_01.py      # Dashboard real conectado ao PostgreSQL
├── exemplos/
│   └── ex1.py               # Exemplos de requisições HTTP
├── src/
│   ├── database.py          # Definição do modelo SQLAlchemy
│   ├── pipeline_0.py        # ETL salvando em TinyDB (JSON)
│   └── pipeline_1.py        # ETL salvando em PostgreSQL
├── bitcoin.json             # Banco de dados TinyDB (JSON)
├── requirements.txt         # Dependências do projeto
├── .env                     # Variáveis de ambiente (credenciais banco)
└── README.md                # Este arquivo
```

## Pré-requisitos

- Python 3.8+
- PostgreSQL (para uso do pipeline_1.py e dashboard_01.py)
- Conta na [Coinbase API](https://api.coinbase.com/v2/prices/spot) (pública, não requer autenticação)

## Instalação

1. Clone o repositório:
    ```sh
    git clone <url-do-repo>
    cd ETL_Project_API_Extract
    ```

2. Crie e ative um ambiente virtual:
    ```sh
    python -m venv .venv
    # Windows:
    .venv\Scripts\activate
    # Linux/Mac:
    source .venv/bin/activate
    ```

3. Instale as dependências:
    ```sh
    pip install -r requirements.txt
    ```

4. Configure o arquivo `.env` com as credenciais do seu banco PostgreSQL:
    ```
    USER_BANCO=seu_usuario
    SENHA_BANCO=sua_senha
    HOST_BANCO=host_do_postgres
    PORTA_BANCO=5432
    NOME_BANCO=nome_do_banco
    ```

## Como Executar

### 1. Pipeline com TinyDB (JSON)

Executa o ETL salvando os dados em um arquivo JSON (`bitcoin.json`):

```sh
python src/pipeline_0.py
```

### 2. Pipeline com PostgreSQL

Executa o ETL salvando os dados em uma tabela do PostgreSQL:

```sh
python src/pipeline_1.py
```

A tabela será criada automaticamente se não existir.

### 3. Dashboards

- **Dashboard de exemplo (dados fictícios):**
    ```sh
    streamlit run app/dashboard_00.py
    ```

- **Dashboard real (dados do PostgreSQL):**
    ```sh
    streamlit run app/dashboard_01.py
    ```

## Observações

- O arquivo [`src/database.py`](src/database.py) define o modelo da tabela `bitcoin_precos` usada no banco.
- O arquivo [`src/pipeline_1.py`](src/pipeline_1.py) faz a extração, transformação e carga dos dados no PostgreSQL.
- O dashboard [`app/dashboard_01.py`](app/dashboard_01.py) lê e exibe os dados do banco em tempo real.
- O arquivo `.env` **não deve ser versionado** (já está no `.gitignore`).

## Licença

Este projeto é apenas para finseducacionais.

---