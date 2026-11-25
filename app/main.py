# Module 6 - Complete app with Pydantic schemas
# Run (from the m06 folder):  fastapi dev app/main.py
from fastapi import FastAPI, HTTPException, status
from typing import Any
from schema.models import ProductCreate, ProductRead, ProductStatus, ProductUpdate
from database import products

app = FastAPI()


# We return a plain dict, so the schema goes in response_model=
# (it validates the output AND hides keys that are not in the schema)
@app.get("/product", response_model=ProductRead)
def get_product(id: int):
    if id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
    return products[id]


@app.post("/product")
def create_product(product: ProductCreate) -> dict[str, int]:
    new_id = max(products.keys()) + 1
    products[new_id] = {
        **product.model_dump(),          # model -> dict, then unpack
        "status": ProductStatus.active,
    }
    return {"id": new_id}


@app.patch("/product", response_model=ProductRead)
def update_product(id: int, body: ProductUpdate):
    if id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")

    # exclude_none=True -> only fields the client really sent
    data = body.model_dump(exclude_none=True)
    if not data:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "No data provided to update")

    products[id].update(data)
    return products[id]


@app.delete("/product")
def delete_product(id: int) -> dict[str, str]:
    if id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
    products.pop(id)
    return {"detail": f"Product with id #{id} is deleted!"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

