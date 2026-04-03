from collections import OrderedDict

import requests
from flask import Flask, render_template

app = Flask(__name__)

DATA_URL = "https://corquaid.github.io/international-space-station-APIs/JSON/people-in-space.json"


def fetch_and_group():
    data = requests.get(DATA_URL).json()
    groups = {}
    for person in data["people"]:
        key = "ISS" if person["iss"] else person["spacecraft"]
        groups.setdefault(key, []).append(person)
    # ISS first, then the rest in insertion order
    ordered = OrderedDict()
    if "ISS" in groups:
        ordered["ISS"] = groups.pop("ISS")
    ordered.update(groups)
    return ordered


@app.route("/")
def index():
    groups = fetch_and_group()
    return render_template("index.html", groups=groups)
