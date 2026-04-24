import random
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

historico = {}

@app.route("/validacao")
def texto():
    return historico

@app.route("/numeropar/<number>")
def numeropar(number):
    c = random.randint(1, 100)
    if (c % 2 == 0):
        historico[number] = c
        return str(c)
    else:
        historico[number] = c+1
        return str(c+1)

@app.route("/numeroimpar/<number>")
def numeroimpar(number):
    c = random.randint(1, 100)
    if (c % 2 != 0):
        historico[number] = c
        return str(c)
    else:
        historico[number] = c+1
        return str(c+1)

@app.route("/requisicao/<id>")
def requisicao(id):
    if not historico.get(str(id)):
        return "id não testado", 404
    else:
        return str(historico.get(str(id)))

@app.route("/salvar/<id>/<numero>")
def salvar(id, numero):
    historico[id] = numero
    return "numero salvo com sucesso"

@app.errorhandler(HTTPException)
def handle_exception(e):
    return "erro"


if __name__ == "__main__":
    app.run()