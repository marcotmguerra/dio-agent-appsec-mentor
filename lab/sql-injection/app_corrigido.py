"""
Laboratório de SQL Injection — versão CORRIGIDA.

A diferença em relação a app.py é uma só: a consulta usa parâmetros
(placeholders "?"), em vez de concatenar o texto digitado dentro do SQL.
O driver do banco trata o valor sempre como dado, nunca como parte do
comando SQL — por isso a injeção deixa de funcionar.

Rode com: python app_corrigido.py
"""

import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB_PATH = "lab.db"


def setup_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conn.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'super-secreta-123')"
    )
    conn.commit()
    conn.close()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # CORRIGIDO: consulta parametrizada. O valor digitado nunca é
    # interpretado como parte do comando SQL, apenas como dado.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return {"status": "ok", "message": "Login bem-sucedido"}
    return {"status": "error", "message": "Usuário ou senha inválidos"}, 401


if __name__ == "__main__":
    setup_db()
    app.run(debug=True)
