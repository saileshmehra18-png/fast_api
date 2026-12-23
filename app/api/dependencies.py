from typing import Annotated
from fastapi import HTTPException,status
from fastapi.params import Depends
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from database.redis import is_jti_blacklisted
from database.models import Seller
from utils import decode_access_token
from services.seller import SellerService
from database.session import get_session
from core.security import oauth2_scheme
from services.product import ProductService


SessionDep =  Annotated[AsyncSession, Depends(get_session)]

async def get_product_service(session:SessionDep):
  return ProductService(session)

#Acess token data
async def get_access_token(token: Annotated[str,Depends(oauth2_scheme)]
):
  data = decode_access_token(token)

  if data is None or await is_jti_blacklisted(data["jti"]):
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="invalid access token"
    )
  return data

# Get logged in seller
async def get_current_seller(
    token_data:Annotated[dict,Depends(get_access_token)],
    session:SessionDep
):
  return await session.get(Seller,UUID(token_data["user"]["id"]))

SellerDep = Annotated[Seller,Depends(get_current_seller)]

ProductDep =  Annotated[ProductService,Depends(get_product_service)]

async def get_seller_service(session:SessionDep):
  return SellerService(session)

SellerServiceDep =  Annotated[SellerService,Depends(get_seller_service)]
