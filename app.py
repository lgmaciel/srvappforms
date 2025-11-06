from flask import Flask, render_template

srv = Flask(__name__)

@srv.route("/")
def get_home():
    return render_template("index.html",nome_pagina="Home")

@srv.route("/posts")
def get_posts():
    return render_template("posts.html",nome_pagina="Posts")

@srv.route("/sobre")
def get_sobre():
    return render_template("sobre.html",nome_pagina="Sobre")

@srv.route("/contato")
def get_contato():
    return render_template("contato.html",nome_pagina="Contato")


if __name__ == "__main__":
    srv.run(
        host="localhost",
        port=5000,
        debug=True
    )