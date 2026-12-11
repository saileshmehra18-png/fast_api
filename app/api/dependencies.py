from typing import Annotated
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database.session import get_session
from services.product import ProductService


SessionDep =  Annotated[AsyncSession, Depends(get_session)]

async def get_product_service(session:SessionDep):
  return ProductService(session)

ServiceDep =  Annotated[ProductService,Depends(get_product_service)]
