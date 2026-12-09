from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

app = FastAPI(title="Product Store API")

products = {
    1001: {"name": "Wireless Mouse", "price": 18.99, "stock": 42},
    1002: {"name": "Mechanical Keyboard", "price": 64.99, "stock": 18},
    1003: {"name": "USB-C Hub", "price": 29.99, "stock": 35},
    1004: {"name": "Laptop Stand", "price": 39.99, "stock": 12},
    1005: {"name": "Webcam", "price": 54.99, "stock": 25},
    1006: {"name": "Bluetooth Speaker", "price": 44.99, "stock": 30},
    1007: {"name": "External SSD", "price": 89.99, "stock": 10},
}

# Warm-up: read the data like any Python dictionary
for id, product in products.items():
    print(id, product["name"], product["price"])

inventory_value = sum(p["price"] * p["stock"] for p in products.values())
print(f"Total inventory value: ${inventory_value:,.2f}")

@app.get("/product")
def get_product():
    return {"name": "Wireless Mouse", "price": 18.99, "stock": 42}


# Scalar API documentation (hidden from the schema itself)
@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )
