import requests
import os
from dotenv import load_dotenv

load_dotenv()
senha_teste = os.getenv("senha_teste")
print(f'Senha de teste: {senha_teste}')

def forma_1():
    url = 'https://jsonplaceholder.typicode.com/posts/1'
    response = requests.get(url)
    data = response.json()
    #print(data)

def forma_2():
    url = 'https://jsonplaceholder.typicode.com/comments'
    params = {'postId': 1}
    response = requests.get(url, params=params)
    comentarios = response.json()
    #print(f'Foram encontrados {len(comentarios)} comentários.')
    #print(response.text)


forma_1()
print('---')
forma_2()