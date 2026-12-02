from fastapi import APIRouter
from app.schemas.product import ProductResponse


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("", response_model=list[ProductResponse])
def get_products():
    return [
        {
            "id": 1,
            "name": "Laptop",
            "description": "Gaming laptop",
            "price":999.99,
            "category": "Electronics",
            "image_url": None,
            "stock": 10
        },
        {
            "id": 2,
            "name": "Mouse",
            "description": "Wireless mouse",
            "price": 49.99,
            "category": "Accessories",
            "image_url": None,
            "stock": 50
        }
    ]