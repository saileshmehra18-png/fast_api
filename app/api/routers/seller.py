from typing import Annotated
from core.security import oauth2_scheme
from fastapi import APIRouter, Depends, HTTPException,status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from api.dependencies import SellerDep,SessionDep
from database.models import Seller
from schema.seller import SellerCreate, SellerRead
from utils import decode_access_token


router = APIRouter(prefix="/seller",tags=['Seller'])

@router.post("/signup")
async def register_seller(seller:SellerCreate,service:SellerDep) -> SellerRead:
  return await service.add(seller)

@router.post("/login")
async def login(
  service:SellerDep,
  request_form: OAuth2PasswordRequestForm = Depends()):

  token = await service.login(request_form.username,request_form.password)

  return {
    "access_token":token,
    "type":"jwt"
  }

@router.get("/dashboard")
async def get_dashboard(
  token: Annotated[str,Depends(oauth2_scheme)],
  session: SessionDep
):
  data = decode_access_token(token)
  if data is None:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="invalid access token"
    )
  seller = await session.get(Seller,data["user"]["id"])
  return seller
