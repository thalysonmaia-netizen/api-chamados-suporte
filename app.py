from contextlib import contextmanager
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, request
from flasgger import Swagger

from validacao import CAMPOS_POST, CAMPOS_PUT, validar_dados

app = Flask(__name__)

app.config["SWAGGER"] = {
    "title": "API de Chamados de Suporte",
    "uiversion": 3
}

swagger = Swagger(app)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "instance" / "chamados.db"


@contextmanager
def conectar_banco():
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row

    try:
        yield conexao
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


def chamado_para_dict(registro):
    return {
        "id": registro["id"],
        "titulo": registro["titulo"],
        "descricao": registro["descricao"],
        "solicitante": registro["solicitante"],
        "prioridade": registro["prioridade"],
        "status": registro["status"]
    }


def resposta_dados_invalidos(erros):
    return jsonify({
        "message": "Dados inválidos.",
        "errors": erros
    }), 400


def resposta_nao_encontrado():
    return jsonify({
        "message": "Chamado não encontrado"
    }), 404


@app.route("/", methods=["GET"])
def inicio():
    """Verificação da API.
    ---
    tags:
      - Início
    responses:
      200:
        description: API em funcionamento
    """
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


@app.route("/chamados", methods=["POST"])
def criar_chamado():
    """Cadastrar um chamado.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          additionalProperties: false
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              minLength: 1
              example: Impressora sem conexão
            descricao:
              type: string
              minLength: 1
              example: A impressora não conecta ao computador.
            solicitante:
              type: string
              minLength: 1
              example: Thalyson
            prioridade:
              type: string
              minLength: 1
              enum:
                - baixa
                - media
                - alta
              example: media
    responses:
      201:
        description: Chamado cadastrado
      400:
        description: Dados inválidos. Retorna message e errors por campo.
    """
    dados = request.get_json(silent=True)
    erros = validar_dados(dados, CAMPOS_POST)

    if erros:
        return resposta_dados_invalidos(erros)

    with conectar_banco() as conexao:
        cursor = conexao.execute(
            """
            INSERT INTO chamados
            (titulo, descricao, solicitante, prioridade, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"],
                "aberto"
            )
        )

        chamado_id = cursor.lastrowid

        registro = conexao.execute(
            "SELECT * FROM chamados WHERE id = ?",
            (chamado_id,)
        ).fetchone()

        chamado = chamado_para_dict(registro)

    return jsonify(chamado), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """Listar todos os chamados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados. Retorna array vazio se não houver registros.
    """
    with conectar_banco() as conexao:
        registros = conexao.execute(
            "SELECT * FROM chamados ORDER BY id"
        ).fetchall()

        chamados = [chamado_para_dict(item) for item in registros]

    return jsonify(chamados), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """Consultar chamado por ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    with conectar_banco() as conexao:
        registro = conexao.execute(
            "SELECT * FROM chamados WHERE id = ?",
            (id,)
        ).fetchone()

    if registro is None:
        return resposta_nao_encontrado()

    return jsonify(chamado_para_dict(registro)), 200


@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """Atualizar um chamado.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          additionalProperties: false
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
            - status
          properties:
            titulo:
              type: string
              minLength: 1
              example: Impressora funcionando
            descricao:
              type: string
              minLength: 1
              example: Problema corrigido.
            solicitante:
              type: string
              minLength: 1
              example: Thalyson
            prioridade:
              type: string
              minLength: 1
              enum:
                - baixa
                - media
                - alta
              example: baixa
            status:
              type: string
              minLength: 1
              enum:
                - aberto
                - em_andamento
                - fechado
              example: fechado
    responses:
      200:
        description: Chamado atualizado
      400:
        description: Dados inválidos. Retorna message e errors por campo.
      404:
        description: Chamado não encontrado
    """
    # Primeiro verifica se o chamado existe.
    with conectar_banco() as conexao:
        existente = conexao.execute(
            "SELECT id FROM chamados WHERE id = ?",
            (id,)
        ).fetchone()

    if existente is None:
        return resposta_nao_encontrado()

    # Só valida e atualiza depois de confirmar a existência.
    dados = request.get_json(silent=True)
    erros = validar_dados(dados, CAMPOS_PUT)

    if erros:
        return resposta_dados_invalidos(erros)

    with conectar_banco() as conexao:
        conexao.execute(
            """
            UPDATE chamados
            SET titulo = ?,
                descricao = ?,
                solicitante = ?,
                prioridade = ?,
                status = ?
            WHERE id = ?
            """,
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"],
                dados["status"],
                id
            )
        )

        registro = conexao.execute(
            "SELECT * FROM chamados WHERE id = ?",
            (id,)
        ).fetchone()

        chamado = chamado_para_dict(registro)

    return jsonify(chamado), 200


@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """Excluir um chamado.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Chamado excluído sem corpo de resposta
      404:
        description: Chamado não encontrado
    """
    with conectar_banco() as conexao:
        cursor = conexao.execute(
            "DELETE FROM chamados WHERE id = ?",
            (id,)
        )

        if cursor.rowcount == 0:
            return resposta_nao_encontrado()

    return "", 204


if __name__ == "__main__":
    if not DATABASE.exists():
        print("Banco não encontrado. Execute: uv run python init_db.py")
    else:
        app.run(debug=True)
