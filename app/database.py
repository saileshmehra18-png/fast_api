import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR / "product.json"

products = {}
with open(JSON_FILE) as file:
    data = json.load(file)
    for value in data:
        products[value["id"]] = value
