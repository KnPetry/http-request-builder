import requests

#URL e headers em variaveis
URL_GET = 'https://httpbin.org/get'
URL_POST = 'https://httpbin.org/post'

user = 'kauan'
senha = 'adminadmin1'

HEADERS = {
    'Accept': 'application/json',
    'Content-Type': 'application/json',
    'User-Agent': 'Meu-Scritp'
}

#Dados do POST
dados = {
    'username': user,
    'password': senha
}

#Defs

def fazer_get(url, headers):
    response = requests.get(url, headers=headers)
    print('GET Status', response.status_code)
    print('GET Body', response.text)
    print('-' * 50)

def fazer_post(url, headers, dados):
    response = requests.post(url, headers=headers, json=dados)
    print('POST Status', response.status_code)
    print('POST Body', response.text)
    print('-' * 50)

#chamadas
fazer_get(URL_GET, HEADERS)
fazer_post(URL_POST, HEADERS, dados)