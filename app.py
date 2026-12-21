from flask import Flask, request

app = Flask(__name__)

# Simulação didática de banco de dados em memória
USUARIOS = {"admin": "admin123"}

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("username", "")
    senha = request.form.get("password", "")

    # ⚠️ VULNERÁVEL: concatenação direta de entrada do usuário
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    # Simulação ilustrativa da execução da query
    if usuario in USUARIOS and USUARIOS[usuario] == senha:
        return f"Login realizado com sucesso. Query executada: {query}"
    return f"Credenciais inválidas. Query executada: {query}"

if __name__ == "__main__":
    app.run(debug=True)
