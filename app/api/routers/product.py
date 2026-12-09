from fastapi import APIRouter, HTTPException, status
from database.models import Product
from database.session import SessionDep
from schema.models import ProductCreate, ProductRead, ProductUpdate

router = APIRouter()


@router.get("/product", response_model=ProductRead)
async def get_product(id: int, session: SessionDep):
    product = await session.get(Product, id)
    if not product:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
        )
    return product


@router.post("/product")
async def create_product(
    product: ProductCreate, session: SessionDep
) -> ProductRead:
    new_product = Product(**product.model_dump())
    session.add(new_product)
    await session.commit()
    await session.refresh(new_product)
    return new_product


@router.patch("/product", response_model=ProductRead)
async def update_product(
    id: int, body: ProductUpdate, session: SessionDep
) -> ProductRead:
    update = body.model_dump(exclude_none=True)
    product = await session.get(Product, id)

    if product is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
        )

    product.sqlmodel_update(update)
    await session.commit()
    await session.refresh(product)
    return product


@router.delete("/product")
async def delete_product(id: int, session: SessionDep) -> dict[str, str]:
    product = await session.get(Product, id)
    if product is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, "Given id doesn't exist!"
        )
    await session.delete(product)
    await session.commit()
    return {"detail": f"Product with id #{id} is deleted!"}
