import random
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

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




if __name__ == "__main__":
    app.run()