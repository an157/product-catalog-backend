from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str
    description: str = ""
    price: float = Field(gt=0)
    category: str
    image_url: str | None = None
    stock: int = Field(default=0, ge=0)


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int

class ProductUpdate(ProductBase):
    pass