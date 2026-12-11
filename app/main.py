from contextlib import asynccontextmanager
from fastapi import FastAPI
from api import routers
from database.session import create_db_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(routers.router)
