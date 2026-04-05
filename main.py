from fastapi import FastAPI
from app.routes import products, users, sales

app = FastAPI(title="Supermarket API")

app.include_router(products.router)
app.include_router(users.router)
app.include_router(sales.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Supermarket API!"}