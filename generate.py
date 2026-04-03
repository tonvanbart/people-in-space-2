import os

from jinja2 import Environment, FileSystemLoader

from data import fetch_and_group

OUTPUT_DIR = "_site"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "index.html")

env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("index.html")

groups = fetch_and_group()
html = template.render(groups=groups)

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_FILE, "w") as f:
    f.write(html)

print(f"Written to {OUTPUT_FILE}")
