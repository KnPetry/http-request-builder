# 📅 Dia 1 – HTTP básico na prática

## Objetivo: 
- Basico sobre BASH, Inicio no GitHub e HTTP basico na pratica.
## Ambiente
- Somente o Terminal
## Observações Técnicas
- Comandos de pipe e redirecionamento + HTTP na unha.
## Testes Realizados
- Testes com o 'curl' e projeto para GitHub criado
## Resultado
- Repositorio criado, Git commit feito, testes com o curl e writeup.md preenchido
## Conclusão
- Dia concluido sem muitos aprendizados novos mas com revisao.

---------------------------------------------------------------------------------------------------------------

# 📅 Dia 2 – HTTP automatizado com Python

## Objetivo: 
- Automatizar requisições HTTP feitas manualmente no Dia 1 usando Python e a biblioteca requests.
## O que foi automatizado: 
- Requisições GET e POST com headers definidos manualmente.
## Diferença entre curl e requests
curl executa requisições de forma manual via CLI.
requests permite automação, reutilização de código e criação de ferramentas ofensivas.
## Resultado
- Ferramenta de requests GET e POST, reutilizaveis.
## Problemas encontrados
Foi necessário alinhar o Content-Type com o método de envio dos dados,
utilizando json= ao invés de data= para evitar inconsistência na requisição.
## Conclusão
Foi possível transformar requisições HTTP manuais em código reutilizável,
permitindo automação e base para futuras ferramentas ofensivas.

---------------------------------------------------------------------------------------------------------------

# 📅 Dia 3 –  Write-up — Aula do Dia 3 (HTTP cru)

## Objetivo
Entender e controlar manualmente requisições HTTP, incluindo headers, cookies, payloads e tratamento de erros, sem depender de comportamentos automáticos da biblioteca.

## O que foi feito
- Requisições GET e POST usando a biblioteca `requests`
- Envio manual de headers HTTP
- Inclusão explícita de cookies no header
- Definição de timeout para evitar travamentos
- Tratamento básico de erros (timeout, falha de conexão e erro genérico)
- Análise de status code, headers de resposta e body

## Pontos importantes observados
- Cookies são enviados via header `Cookie` e podem ser forjados manualmente
- O servidor responde com status codes diferentes dependendo da requisição
- Headers de resposta trazem metadados críticos sobre o servidor e o conteúdo
- Limitar o tamanho do body exibido facilita debug e evita poluição de saída

## Erros tratados
- Timeout: quando o servidor demora a responder
- ConnectionError: quando não há conexão com o host
- Exception genérica: para capturar falhas inesperadas

## Aprendizado principal
HTTP não é mágico. Toda requisição é apenas:
- Método
- Headers
- Body

Ter controle total disso é essencial para sniffing, análise de tráfego, automação e segurança ofensiva.

## Próximos passos
- Inspecionar requisições reais no navegador
- Comparar requests do Python com tráfego capturado
- Preparar ambiente para sniffing de rede

## Aviso ético
Este projeto é apenas para estudo e aprendizado.
Nunca utilizar essas técnicas contra sistemas sem autorização explícita.

