from sqlalchemy.ext.asyncio import AsyncSession
from database.models import Seller
from schema.seller import SellerCreate
from passlib.context import CryptContext

# Initialize object
pwd_context = CryptContext(schemes="bcrypt")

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
