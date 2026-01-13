import requests

# URLs
URL_GET = 'https://httpbin.org/get'
URL_POST = 'https://httpbin.org/post'

# Dados de exemplo
user = 'kauan'
senha = 'adminadmin1'

# Headers com cookies manuais 
HEADERS = {
    'Accept': 'application/json',
    'Content-Type': 'application/json',
    'User-Agent': 'Meu-Script',
    'Cookie': 'meu_cookie=12345'  # exemplo de cookie manual
}

# Dados do POST
DADOS = {
    'username': user,
    'password': senha
}

# Função GET
def fazer_get(url, headers, timeout=5):
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        status = response.status_code
        body = response.text[:300]  # apenas os primeiros 300 chars
        response_headers = response.headers
        return status, response_headers, body
    except requests.exceptions.Timeout:
        return None, None, 'Erro: Timeout'
    except requests.exceptions.ConnectionError:
        return None, None, 'Erro: Falha de conexão'
    except Exception as e:
        return None, None, f'Erro inesperado: {e}'

# Função POST
def fazer_post(url, headers, dados, timeout=5):
    try:
        response = requests.post(url, headers=headers, json=dados, timeout=timeout)
        status = response.status_code
        body = response.text[:300]  # apenas os primeiros 300 chars
        response_headers = response.headers
        return status, response_headers, body
    except requests.exceptions.Timeout:
        return None, None, 'Erro: Timeout'
    except requests.exceptions.ConnectionError:
        return None, None, 'Erro: Falha de conexão'
    except Exception as e:
        return None, None, f'Erro inesperado: {e}'

# Chamadas e prints fora das funções
status_get, headers_get, body_get = fazer_get(URL_GET, HEADERS)
print('[GET] Status:', status_get)
print('[GET] Body:', body_get)
print('-' * 50)

status_post, headers_post, body_post = fazer_post(URL_POST, HEADERS, DADOS)
print('[POST] Status:', status_post)
print('[POST] Body:', body_post)
print('-' * 50)
