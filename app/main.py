# Module 6 - Complete app with Pydantic schemas
# Run (from the m06 folder):  fastapi dev app/main.py
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, status
from typing import Any
from sqlmodel import Session
from database.models import Product
from database.session import create_db_tables, get_session
from schema.models import ProductCreate, ProductRead, ProductStatus, ProductUpdate
from sql_lite import Database, managed_db



@asynccontextmanager
async def lifespan(app: FastAPI):
   create_db_tables()
   yield
   # Cleanup code can go here, if needed

app = FastAPI(lifespan=lifespan)


# We return a plain dict, so the schema goes in response_model=
# (it validates the output AND hides keys that are not in the schema)
@app.get("/product", response_model=ProductRead)
def get_product(id: int,session:Session= Depends(get_session)):
  product = session.get(Product,id)
  if not product:
      raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
  return product


@app.post("/product")
def create_product(product: ProductCreate, session: Session = Depends(get_session)) ->ProductRead:
    new_product = Product(**product.model_dump())
    session.add(new_product)
    session.commit()
    session.refresh(new_product)
    return new_product


@app.patch("/product", response_model=ProductRead)
def update_product(id: int, body: ProductUpdate, session: Session = Depends(get_session))-> ProductRead:

  update = body.model_dump(exclude_none=True)
  product = session.get(Product,id)

  if product is None:
    raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")

  product.sqlmodel_update(update)
  session.commit()
  session.refresh(product)
  return product


@app.delete("/product")
def delete_product(id: int, session: Session = Depends(get_session)) -> dict[str, str]:

  product = session.get(Product,id)
  if product is None:
    raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
  session.delete(product)
  session.commit()
  return {"detail": f"Product with id #{id} is deleted!"}
