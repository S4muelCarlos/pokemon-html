from flask import Flask
from markupsafe import escape
from flask import render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>robux grátis, apenas me dê sua senha do cartão virtual!</p>"

@app.route("/desperneador")
def desperneador():
    return "<p>desperneador ama robuxis</p>"

@app.route('/user/<cachorro>')
def show_user_profile(cachorro):
    return f'User {escape(cachorro)}'

@app.route('/hello/')
@app.route('/hello/<carlinhos>')
def hello(carlinhos=None):
    return render_template('jogar.html', person=carlinhos)

@app.route('/hello/')
@app.route('/hello/carlinhos/<selecionar>')
def hello(carlinhos=None):
    return render_template('selecione.html', person=carlinhos)
