# API de Chamados de Suporte

Projeto desenvolvido em Python com Flask, SQLite e Flasgger.

A API permite cadastrar, listar, consultar, atualizar e excluir chamados de suporte, mantendo os registros armazenados em um banco de dados SQLite.

## Tecnologias utilizadas

- Python 3
- Flask
- SQLite
- Flasgger
- Swagger 2.0
- uv

## Requisitos

- Python instalado.
- uv instalado.
- Git instalado.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/thalysonmaia-netizen/api-chamados-suporte.git
cd api-chamados-suporte
```

Instale as dependências:

```bash
uv sync
```

## Inicialização do banco de dados

Execute:

```bash
uv run python init_db.py
```

Esse comando cria o banco SQLite e a tabela de chamados caso ainda não existam, preservando os registros já armazenados.

## Executar a API

```bash
uv run python app.py
```

A API ficará disponível em:

http://127.0.0.1:5000/

## Documentação Swagger

Acesse:

http://127.0.0.1:5000/apidocs/

## Exemplos de requisições

### Cadastrar chamado

Método: POST

Endpoint:

`/chamados`

Exemplo de JSON:

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador não apresenta sinal de energia.",
  "solicitante": "João",
  "prioridade": "alta"
}
```

O sistema gera automaticamente o ID e define o status inicial como `aberto`.

### Atualizar chamado

Método: PUT

Endpoint:

`/chamados/1`

Exemplo de JSON:

```json
{
  "titulo": "Computador com problema",
  "descricao": "Foi identificada uma falha na fonte de alimentação.",
  "solicitante": "João",
  "prioridade": "media",
  "status": "em andamento"
}
```

## Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | / | Verificar funcionamento da API |
| POST | /chamados | Cadastrar chamado |
| GET | /chamados | Listar chamados |
| GET | /chamados/<id> | Consultar chamado |
| PUT | /chamados/<id> | Atualizar chamado |
| DELETE | /chamados/<id> | Excluir chamado |

## Banco de dados

O banco utilizado é SQLite e fica armazenado localmente em:

`instance/chamados.db`

A pasta `instance/` não deve ser enviada ao GitHub, pois contém o banco de dados local.

## Testes

Os testes funcionais e de persistência estão documentados no arquivo `TESTES.md`.

## Validação dos dados – Semana 05

A API realiza validações nos dados recebidos durante o cadastro e a atualização dos chamados.

### Regras de validação

- Todos os campos obrigatórios devem ser enviados.
- Os campos devem conter valores do tipo texto.
- Não são aceitos valores nulos.
- Não são aceitos textos vazios ou contendo apenas espaços.
- Campos adicionais não são permitidos.
- A prioridade deve ser: baixa, media ou alta.
- O status deve ser: aberto, em_andamento ou fechado.

### Cadastro – POST /chamados

Campos obrigatórios:
- titulo
- descricao
- solicitante
- prioridade

O ID é gerado automaticamente pelo banco de dados e o status inicial é definido como aberto.

### Atualização – PUT /chamados/{id}

Campos obrigatórios:
- titulo
- descricao
- solicitante
- prioridade
- status

O ID deve ser informado somente na URL.

### Respostas de validação

- HTTP 400: dados inválidos.
- HTTP 404: chamado não encontrado.
- HTTP 201: chamado cadastrado.
- HTTP 200: consulta ou atualização realizada.
- HTTP 204: chamado excluído com sucesso.

As respostas de erro utilizam JSON com as propriedades message e errors.
