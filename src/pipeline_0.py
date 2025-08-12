import requests
from tinydb import TinyDB
from datetime import datetime
import time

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

def salvar_dados_tinydb(dados, db_name = 'bitcoin.json'):
    db = TinyDB(db_name)
    db.insert(dados)
    print(f'Dados salvos no banco de dados som sucesso!')


if __name__ == "__main__":
    while True:
        dados = extrair_dados_bitcoin()
        dados_transformados = transformar_dados_bitcoin(dados)
        salvar_dados_tinydb(dados_transformados)
        time.sleep(15)  # Espera 15 segundos antes de buscar novamente
