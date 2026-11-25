import json

products = {}
with open("product.json") as file:
  data = json.load(file)
  for value in data:
    products[value["id"]] = value

print(products)

def save():
  with open("product.json","w") as file:
    json.dump(list(products.values()),file)
