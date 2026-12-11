from fastapi import APIRouter

router = APIRouter(prefix="/seller",tags=['Product'])

@router("/signup")
async def register_seller(seller:SellerCreate):
