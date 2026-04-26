from pydantic import BaseModel, Field
from typing import Optional


class Product(BaseModel):
    id: int
    name: str
    price: float


class OrderRequest(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    note: Optional[str] = Field(default=None, max_length=200)


class OrderResponse(BaseModel):
    message: str
    order: OrderRequest