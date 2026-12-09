from contextlib import asynccontextmanager
from fastapi import FastAPI
from api.routers.product import router as product_router
from database.session import create_db_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(product_router)
