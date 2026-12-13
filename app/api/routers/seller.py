from fastapi import APIRouter
from api.dependencies import SellerDep
from database.models import Seller
from schema.seller import SellerCreate, SellerRead

router = APIRouter(prefix="/seller",tags=['Seller'])

@router.post("/signup")
async def register_seller(seller:SellerCreate,service:SellerDep) -> SellerRead:
  return await service.add(seller)
