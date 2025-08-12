import requests
import os
from dotenv import load_dotenv
from datetime import datetime
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import BitcoinPreco, Base

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Lê as variáveis de ambiente
POSTGRES_USER = os.getenv('USER_BANCO')
POSTGRES_PASSWORD = os.getenv('SENHA_BANCO')    
POSTGRES_HOST = os.getenv('HOST_BANCO')
POSTGRES_PORT = os.getenv('PORTA_BANCO')
POSTGRES_DB = os.getenv('NOME_BANCO')

DATABASE_URL = f'postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}'

# Cria a engine do SQLAlchemy
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def criar_tabela():
    Base.metadata.create_all(engine)
    print("Tabelas criada/verificada com sucesso!")

def extrair_dados_bitcoin():
    url = 'https://api.coinbase.com/v2/prices/spot'
    response = requests.get(url)
    dados = response.json()
    return dados

def transformar_dados_bitcoin(dados):
    valor = dados['data']['amount']
    criptomoeda = dados['data']['base']
    moeda = dados['data']['currency']

    dados_transformados = {
        'valor': valor, 
        'criptomoeda': criptomoeda,
        'moeda': moeda,
        'timestamp': datetime.now().isoformat()
        
    }

    return dados_transformados

def salvar_dados_postgres(dados):
    session = Session()
    novo_registro = BitcoinPreco(**dados)
    session.add(novo_registro)
    session.commit()
    session.close()
    print(f"Dados salvos: {dados} no PostgrelSQL")


if __name__ == "__main__":
    criar_tabela()
    print("Iniciando o processo de ETL...")
    while True:
        dados = extrair_dados_bitcoin()
        if dados:
            dados_transformados = transformar_dados_bitcoin(dados)
            print(f"Dados extraídos e transformados: {dados_transformados}")
            salvar_dados_postgres(dados_transformados)
            time.sleep(15)  # Espera 15 segundos antes de buscar novamente
