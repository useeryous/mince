from flask import Flask, render_template_string ,send_from_directory
import os

app = Flask(
    __name__,
    template_folder='./app',
    static_folder='./app/pages',
)

@app.route('/')
def index():
    return send_from_directory("../app", 'index.html')

@app.route("api/message")
def message():
    return "Hello from the server!"