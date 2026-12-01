from datetime import datetime
from sqlmodel import Enum, Field, SQLModel

class ProductCategory(str,Enum):
  ELECTRONICS = "electronics",
  CLOTHING = "clothing",
  ACCESSORIES = "accessories",
  PERIPHERALS = "peripherals"



class Product(SQLModel, tble=True):
  __tablename__ = "products"
  id: int | None = Field(default=None, primary_key=True)
  name: str = Field(
    description =
    "Product title",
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
  category: ProductCategory
  created_at: datetime = Field(
    default_factory = datetime.now)
