from fastapi import APIRouter, HTTPException, status
from database.models import Product
from database.session import ServiceDep
from schema.models import ProductCreate, ProductRead, ProductUpdate

router = APIRouter()


@router.get("/product", response_model=ProductRead)
async def get_product(id: int, service: ServiceDep):

    product = await service.get(id)

    if not product:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
        )
    return product


@router.post("/product")
async def create_product(
  product: ProductCreate, service: ServiceDep
) -> ProductRead:
  return await service.add(product)


@router.patch("/product", response_model=ProductRead)
async def update_product(
  id: int, body: ProductUpdate, service: ServiceDep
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


@router.delete("/product")
async def delete_product(id: int, service: ServiceDep) -> dict[str, str]:

  if not await service.delete(id):
    raise HTTPException(
        status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
    )

  return {"detail": f"Product with id #{id} is deleted!"}
