import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"
DATABASE = INSTANCE_DIR / "chamados.db"
SCHEMA = BASE_DIR / "schema.sql"


def inicializar_banco():
    INSTANCE_DIR.mkdir(exist_ok=True)

    conexao = sqlite3.connect(DATABASE)

    try:
        with open(SCHEMA, "r", encoding="utf-8") as arquivo:
            conexao.executescript(arquivo.read())

        conexao.commit()
        print("Banco de dados inicializado com sucesso!")
        print(f"Local do banco: {DATABASE}")

    finally:
        conexao.close()


if __name__ == "__main__":
    inicializar_banco()
