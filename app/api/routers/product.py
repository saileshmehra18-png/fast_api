from fastapi import APIRouter, HTTPException, status
from uuid import UUID
from database.models import Product
from api.dependencies import ProductDep, SellerDep
from schema.product import ProductCreate, ProductRead, ProductUpdate



router = APIRouter(prefix='/product',tags=['product'])


@router.get("/", response_model=ProductRead)
async def get_product(
   id: UUID, service: ProductDep, _:SellerDep):

    product = await service.get(id)

    if not product:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
        )
    return product


@router.post("/")
async def create_product(
  product: ProductCreate,
  service: ProductDep,
  seller:SellerDep
) -> ProductRead:
  return await service.add(product,seller)


@router.patch("/", response_model=ProductRead)
async def update_product(
  id: int, body: ProductUpdate, service: ProductDep,_:SellerDep
) -> ProductRead:
  update = body.model_dump(exclude_none=True)

  if not update:
    raise HTTPException(
      status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
    )

  product = await service.update(id,update)
  if product is None:
    raise HTTPException(
      status_code=404,
      detail= "Product dosen't exist with this id"
    )
  return product


@router.delete("/")
async def delete_product(id: int, service: ProductDep,_:SellerDep) -> dict[str, str]:

  if not await service.delete(id):
    raise HTTPException(
        status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
    )

  return {"detail": f"Product with id #{id} is deleted!"}
