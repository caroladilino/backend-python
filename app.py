import random
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

@app.route("/texto")
def texto():
    return "string"

@app.route("/numeropar")
def numeropar():
    c = random.randint(1, 100)
    if (c % 2 == 0):
        return str(c)
    else:
        return str(c+1)

@app.route("/numeroimpar")
def numeroimpar():
    c = random.randint(1, 100)
    if (c % 2 != 0):
        return str(c)
    else:
        return str(c+1)

if __name__ == "__main__":
    app.run()