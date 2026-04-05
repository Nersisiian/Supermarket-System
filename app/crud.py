from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Product, User
from .schemas import ProductCreate, UserCreate
from passlib.hash import bcrypt

async def create_product(db: AsyncSession, product: ProductCreate):
    db_product = Product(**product.dict())
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product

async def get_products(db: AsyncSession):
    result = await db.execute(select(Product))
    return result.scalars().all()

async def create_user(db: AsyncSession, user: UserCreate):
    hashed_password = bcrypt.hash(user.password)
    db_user = User(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user