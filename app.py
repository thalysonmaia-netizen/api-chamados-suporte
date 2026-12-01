
from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista para armazenar os chamados em memória
chamados = []

# Identificador inicial
proximo_id = 1


# Rota inicial da atividade anterior
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


# 1. Cadastrar um chamado
@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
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


# 2. Listar todos os chamados
@app.route("/chamados", methods=["GET"])
def listar_chamados():
    return jsonify(chamados), 200


# 3. Consultar chamado por identificador
@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):

    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({
        "mensagem": "Chamado não encontrado"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)
