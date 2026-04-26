from typing import Optional
from pydantic import BaseModel, Field


class OrderRequest(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    note: Optional[str] = Field(default=None, max_length=200)