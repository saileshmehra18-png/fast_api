from enum import Enum
import random
from pydantic import BaseModel,Field
from uuid import UUID
from database.models import Seller

def random_warehouse() -> int:
  return random.randint(1,5)


class ProductStatus(str,Enum):
  active= "active"
  low_stock = "low_stock"
  out_of_stock = "out_of_stock"

class BaseProduct(BaseModel):
  name: str = Field(
    description = "Product title",
    min_length = 3,
    max_length = 100,
  )
  price: float  = Field(
    description = "price in usd",
    gt = 0,
    le = 1000,
  )
  stock: int = Field(
    description = "unit available in warehouse",
    gt = 0
  )

class ProductCreate(BaseProduct):
  pass

class ProductRead(BaseProduct):
  id:UUID
  seller:Seller

class ProductUpdate(BaseModel):
  name: str |None= Field(
    default=None,
    description = "Product title",
    min_length = 3,
    max_length = 100,
  )
  price: float|None  = Field(
    default = None,
    description = "price in usd",
    gt = 0,
    le = 1000,
  )
  stock: int|None = Field(
    default = None,
    description = "unit available in warehouse",
    gt = 0
  )
