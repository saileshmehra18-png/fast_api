from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException,status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from api.dependencies import SellerServiceDep,SessionDep
from database.models import Seller
from schema.seller import SellerCreate, SellerRead


router = APIRouter(prefix="/seller",tags=['Seller'])

@router.post("/signup")
async def register_seller(seller:SellerCreate,service:SellerServiceDep) -> SellerRead:
  return await service.add(seller)

@router.post("/login")
async def login(
  service:SellerServiceDep,
  request_form: OAuth2PasswordRequestForm = Depends()):

  token = await service.login(request_form.username,request_form.password)

  return {
    "access_token":token,
    "type":"jwt"
  }
