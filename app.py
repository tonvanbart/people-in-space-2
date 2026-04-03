from flask import Flask, render_template

from data import fetch_and_group

app = Flask(__name__)


@app.route("/")
def index():
    groups = fetch_and_group()
    return render_template("index.html", groups=groups)
