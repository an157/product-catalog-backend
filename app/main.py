from fastapi import FastAPI
from app.routers import products

app = FastAPI(
    title="Product Catalog API",
    version="1.0.0"
)

app.include_router(products.router)


@app.get("/")
def home():
    return {"message": "Product Catalog Backend"}
