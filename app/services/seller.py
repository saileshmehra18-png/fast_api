from utils import generate_access_token
from config import security_settings as st
from fastapi import HTTPException
import jwt
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from database.models import Seller
from schema.seller import SellerCreate
from passlib.context import CryptContext

# Initialize object
pwd_context = CryptContext(schemes=["bcrypt"])

class SellerService:
  def __init__(self,session:AsyncSession):
    self.session = session

  async def add(self,credentials:SellerCreate) -> Seller:
    seller = Seller(
      **credentials.model_dump(exclude={"password"}),
      password_hash = pwd_context.hash(credentials.password)
    )
    self.session.add(seller)
    await self.session.commit()
    await self.session.refresh(seller)
    return seller

  async def login(self,email,password)->str:
    #validating credentials in the clinet request
    result = await self.session.execute(select(Seller).where(Seller.email == email))
    seller = result.scalar()

    if seller is None or not pwd_context.verify(password,seller.password_hash):
      raise HTTPException(
        status_code=401,
        detail="Email or password is not correct"
      )
    #Generate Acess token
    token = generate_access_token(
      {
        "user":{
          "id": str(seller.id)
        }
      }
    )
    return token
