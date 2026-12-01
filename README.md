
# API de Chamados de Suporte

## Identificação do estudante

- Nome: Thalyson de Sousa Batista Maia
- Projeto: API de Chamados de Suporte
- Atividade: Semana 02

## Descrição

API desenvolvida com Flask para gerenciamento de chamados de suporte.

A aplicação permite cadastrar, listar e consultar chamados por identificador.

Os dados são armazenados em memória utilizando estruturas de dados do Python, sem utilização de banco de dados.

## Tecnologias utilizadas

- Python
- Flask
- uv
- JSON

## Como executar o projeto

1. Clone o repositório:

   git clone https://github.com/thalysonmaia-netizen/api-chamados-suporte.git

2. Entre na pasta:

   cd api-chamados-suporte

3. Instale as dependências:

   uv sync

4. Execute a aplicação:

   uv run python app.py

A API estará disponível em:

http://127.0.0.1:5000

## Endpoints

### 1. Rota inicial

GET /

Retorna uma mensagem informando que a API está funcionando.

### 2. Cadastrar chamado

POST /chamados

Exemplo de JSON:

{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}

Retorna o chamado cadastrado com identificador,
status inicial aberto e HTTP 201.

### 3. Listar chamados

GET /chamados

Retorna todos os chamados cadastrados.

Quando não existem registros, retorna um array vazio.

### 4. Consultar chamado por ID

GET /chamados/1

Retorna os dados do chamado correspondente.

Caso não seja encontrado, retorna HTTP 404
com a mensagem "Chamado não encontrado".

## Observação

Os dados são armazenados apenas em memória.
Portanto, são perdidos quando o servidor é reiniciado.
