from flask import Flask

from utils import *

from leitura import leitura
from objetos import objetos
from piso import piso

app = Flask("neoview")

@app.route("/")
def root():
    return response(Status.OKAY, data="Flask App Running")

@app.route("/text-read")
def text_read():
    return leitura()

@app.route("/objects")
def objects():
    return objetos()

@app.route("/floor")
def floor():
    return piso()

app.run("0.0.0.0", port=8080)