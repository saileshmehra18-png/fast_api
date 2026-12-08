from pathlib import Path
from typing import Annotated
from fastapi.params import Depends
from sqlmodel import SQLModel, Session
from sqlalchemy import create_engine
from .models import Product

DB_PATH = Path(__file__).resolve().parent.parent / "products.db"
engine = create_engine(f"sqlite:///{DB_PATH}", echo=True, connect_args={"check_same_thread": False})

# sessionlocal = sessionmaker(autocmmmit=False, autoflush=False, bind=engine)

def create_db_tables():
  SQLModel.metadata.create_all(bind=engine)

def get_session():
  with Session(engine) as session:
    yield session

SessionDep =  Annotated[Session,Depends(get_session)]
