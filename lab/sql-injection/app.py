"""
Laboratório de SQL Injection — versão VULNERÁVEL (de propósito).

Uso exclusivo em ambiente de estudo local. Não exponha este código na
internet nem use com dados reais.

Rode com: python app.py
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

    # VULNERÁVEL: a consulta é montada juntando diretamente o que a
    # pessoa digitou, sem nenhum tratamento. Isso é SQL Injection (CWE-89).
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        return {"status": "ok", "message": "Login bem-sucedido"}
    return {"status": "error", "message": "Usuário ou senha inválidos"}, 401


if __name__ == "__main__":
    setup_db()
    app.run(debug=True)
