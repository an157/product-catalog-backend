
from fastapi import APIRouter, HTTPException
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate
)

S3_BASE_URL = "https://product-catalog-images-an157.s3.us-east-2.amazonaws.com"

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


products_db = [
    {
        "id": 1,
        "name": "Laptop",
        "description": "Gaming laptop",
        "price": 999.99,
        "category": "Electronics",
        "image_url": f"{S3_BASE_URL}/products/laptop.jpg",
        "stock": 10
    },
    {
        "id": 2,
        "name": "Mouse",
        "description": "Wireless mouse",
        "price": 49.99,
        "category": "Accessories",
        "image_url": f"{S3_BASE_URL}/products/mouse.jpg",
        "stock": 50
    },
    {
        "id": 3,
        "name": "Keyboard",
        "description": "Mechanical keyboard",
        "price": 89.99,
        "category": "Accessories",
        "image_url": f"{S3_BASE_URL}/products/keyboard.jpg",
        "stock": 30
    },
    {
        "id": 4,
        "name": "Monitor",
        "description": "27-inch monitor",
        "price": 249.99,
        "category": "Electronics",
        "image_url": f"{S3_BASE_URL}/products/monitor.jpg",
        "stock": 20
    }
]


@router.get("", response_model=list[ProductResponse])
def get_products():
    return products_db

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):

    for product in products_db:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(product: ProductCreate):

    new_id = max(
        (p["id"] for p in products_db),
        default=0
    ) + 1

    new_product = product.model_dump()

    new_product["id"] = new_id

    products_db.append(new_product)

    return new_product


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate):

    for i, p in enumerate(products_db):

        if p["id"] == product_id:

            updated_product = product.model_dump()

            updated_product["id"] = product_id

            products_db[i] = updated_product

            return updated_product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )

@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int):

    for i, product in enumerate(products_db):

        if product["id"] == product_id:

            products_db.pop(i)

            return

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )