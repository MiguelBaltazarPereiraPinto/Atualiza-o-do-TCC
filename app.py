from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        role = request.form.get("role")

        # Exemplo simples de validação
        if email == "mimi@gmail.com" and senha == "1343":
            return f"Bem-vindo {role.capitalize()} {email}!"
        else:
            return "Usuário ou senha inválidos!"
        
    # Quando acessa via GET, só mostra o HTML
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
