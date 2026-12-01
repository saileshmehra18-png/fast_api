from requests import session
from sqlalchemy import create_engine

engine = create_engine("sqlite:///product.db",echo=True,connect_args={"check_same_thread":False})
sessionlocal = sessionmaker(autocmmmit=False, autoflush=False, bind=engine)
