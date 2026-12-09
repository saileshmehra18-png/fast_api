from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker
from fastapi.params import Depends
from sqlmodel import SQLModel
from services.product import ProductService
from config import settings


# step 1: create database engine asynchronously
engine = create_async_engine(settings.POSTGRES_URL, echo=True)

#3. create session asynchronously
async_session = async_sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)

#2. create table asynchronously
async def create_db_tables():
  async with engine.begin() as connection:
    await connection.run_sync(SQLModel.metadata.create_all)

# 4. Dependency to get session
async def get_session():
  async with async_session() as session:
    yield session


SessionDep =  Annotated[AsyncSession, Depends(get_session)]

async def get_product_service(session:SessionDep):
  return ProductService(session)

ServiceDep =  Annotated[ProductService,Depends(get_product_service)]
