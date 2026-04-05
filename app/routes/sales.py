from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from ..db import get_db
from ..models import Sale, Product, User
from ..schemas import ProductResponse

router = APIRouter(prefix="/sales", tags=["sales"])

from pydantic import BaseModel

class SaleCreate(BaseModel):
    product_id: int
    user_id: int
    quantity: int

class SaleResponse(BaseModel):
    id: int
    product_id: int
    user_id: int
    quantity: int
    total_price: float

    class Config:
        orm_mode = True

@router.post("/", response_model=SaleResponse)
async def create_sale(sale: SaleCreate, db: AsyncSession = Depends(get_db)):
    # Проверяем продукт
    result = await db.execute(select(Product).where(Product.id == sale.product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if sale.quantity > product.quantity:
        raise HTTPException(status_code=400, detail="Not enough product in stock")

    # Проверяем пользователя
    result = await db.execute(select(User).where(User.id == sale.user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    total_price = product.price * sale.quantity

    new_sale = Sale(
        product_id=product.id,
        user_id=user.id,
        quantity=sale.quantity,
        total_price=total_price
    )
    product.quantity -= sale.quantity  

    db.add(new_sale)
    await db.commit()
    await db.refresh(new_sale)

    return new_sale

@router.get("/", response_model=List[SaleResponse])
async def list_sales(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Sale))
    sales = result.scalars().all()
    return sales