# HTTP Request Builder

Primeiro projeto prático de Cybersecurity, focado em entender e controlar requisições HTTP de forma manual, sem abstrações mágicas.

## Contexto
Este projeto foi desenvolvido durante os primeiros dias de estudo em Cybersecurity, com o objetivo de compreender como o tráfego HTTP realmente funciona por baixo das bibliotecas de alto nível.

A ideia não foi automatizar ataques, mas dominar os fundamentos que tornam análise de tráfego, sniffing e testes de segurança possíveis.

## Objetivo do Projeto
- Entender HTTP na prática
- Controlar headers, cookies e payloads manualmente
- Analisar respostas do servidor (status code, headers e body)
- Criar base sólida para estudos futuros em segurança ofensiva

## Tecnologias Utilizadas
- Python
- Biblioteca `requests`
- HTTP / HTTPS
- Git

## Funcionalidades Implementadas
- Requisições GET e POST
- Envio manual de headers
- Inclusão explícita de cookies
- Definição de timeout
- Tratamento básico de erros:
  - Timeout
  - Falha de conexão
  - Erros inesperados
- Exibição controlada da resposta:
  - Status code
  - Headers de resposta
  - Primeiros 300 caracteres do body


## Aprendizados
- HTTP não é mágico: é método, header e body
- Cookies são apenas dados enviados via header
- Status codes representam decisões do servidor
- Timeout e tratamento de erro são obrigatórios em scripts reais
- Estrutura de projeto importa desde o início

## Próximos Passos
- Análise de tráfego real
- Sniffing de pacotes
- Comparação entre requests do código e tráfego capturado
- Estudos em autenticação e sessões

## Aviso Ético
Este projeto foi desenvolvido exclusivamente para fins educacionais.
Nenhuma técnica aqui deve ser utilizada contra sistemas sem autorização explícita.

