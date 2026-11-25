from enum import Enum
import random
from pydantic import BaseModel,Field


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
  warehouse: int = Field(
    description = "Warehouse Code (1-5)",
    default_factory = random_warehouse,
  )

class ProductCreate(BaseProduct):
  pass

class ProductRead(BaseProduct):
  status:ProductStatus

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
  warehouse: int|None = Field(
    default = None,
    description = "Warehouse Code (1-5)",
    # default_factor = random_warehouse
  )
