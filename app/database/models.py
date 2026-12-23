from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4,UUID
from typing import List
from pydantic import EmailStr
from sqlalchemy import Column
from sqlmodel import Field, Relationship, SQLModel
from sqlalchemy.dialects import postgresql

# class ProductCategory(str,Enum):
#   ELECTRONICS = "electronics"
#   CLOTHING = "clothing"
#   ACCESSORIES = "accessories"
#   PERIPHERALS = "peripherals"



class Product(SQLModel, table=True):
  __tablename__ = "products"
  id: UUID =  Field(sa_column=Column(
    postgresql.UUID,
    primary_key= True,
    default = uuid4
    ))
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
  # category: ProductCategory
  created_at: datetime = Field(
    default_factory=lambda: datetime.now(timezone.utc)
  )
  seller_id: UUID = Field(
    foreign_key="seller.id"
  )

  seller: Seller = Relationship(back_populates="product",sa_relationship_kwargs={"lazy":"selectin"})




class Seller(SQLModel, table=True):
  id: UUID =  Field(sa_column=Column(
    postgresql.UUID,
    primary_key= True,
    default = uuid4
  ))
  name: str
  email: EmailStr
  password_hash : str
  address: str
  product: List[Product]  = Relationship(back_populates="seller")
