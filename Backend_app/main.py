from fastapi import FastAPI
from Backend_app.models import Product, OrderRequest, OrderResponse
from Backend_app.data import PRODUCTS
app = FastAPI(title="Backend API", version="1.0.0")


@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "service": "backend"
    }


@app.get("/products", response_model=list[Product])
async def get_products():
    return PRODUCTS


@app.post("/orders", response_model=OrderResponse)
async def create_order(order: OrderRequest):
    return OrderResponse(
        message="Order created successfully",
        order=order
    )