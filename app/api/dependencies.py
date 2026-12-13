from typing import Annotated
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from services.seller import SellerService
from database.session import get_session
from services.product import ProductService


SessionDep =  Annotated[AsyncSession, Depends(get_session)]

async def get_product_service(session:SessionDep):
  return ProductService(session)

ProductDep =  Annotated[ProductService,Depends(get_product_service)]

async def get_seller_service(session:SessionDep):
  return SellerService(session)

SellerDep =  Annotated[SellerService,Depends(get_seller_service)]
