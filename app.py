
from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

# Configuração da documentação Swagger 2.0
app.config["SWAGGER"] = {
    "title": "API de Chamados de Suporte",
    "uiversion": 3
}

swagger = Swagger(app)

# Lista para armazenar os chamados em memória
chamados = []

# Identificador inicial
proximo_id = 1


# ROTA INICIAL
@app.route("/", methods=["GET"])
def inicio():
    """
    Rota inicial da API
    ---
    tags:
      - Início
    responses:
      200:
        description: API funcionando corretamente
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


# 1. CADASTRAR UM CHAMADO
@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    """
    Cadastrar um novo chamado
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        description: Dados necessários para cadastrar um chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: Impressora não está conectando ao computador
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso
      400:
        description: Dados inválidos ou ausentes
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto"
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


# 2. LISTAR TODOS OS CHAMADOS
@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Listar todos os chamados
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados. Retorna array vazio quando não existem registros.
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: Impressora não está funcionando
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(chamados), 200


# 3. CONSULTAR CHAMADO POR ID
@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """
    Consultar um chamado pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
        example: 1
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({
        "mensagem": "Chamado não encontrado"
    }), 404


# 4. ATUALIZAR CHAMADO
@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """
    Atualizar os dados de um chamado existente
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será atualizado
        example: 1
      - in: body
        name: chamado
        required: true
        description: Novos dados do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora funcionando novamente
            descricao:
              type: string
              example: Problema resolvido após manutenção
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: concluido
            prioridade:
              type: string
              example: baixa
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]

            return jsonify(chamado), 200

    return jsonify({
        "mensagem": "Chamado não encontrado"
    }), 404


# 5. EXCLUIR CHAMADO
@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """
    Excluir um chamado pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será excluído
        example: 1
    responses:
      204:
        description: Chamado excluído com sucesso. Sem corpo na resposta.
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            chamados.remove(chamado)
            return "", 204

    return jsonify({
        "mensagem": "Chamado não encontrado"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)
