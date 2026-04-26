from fastapi import FastAPI
from Backend_app.models import Product, OrderRequest, OrderResponse

app = FastAPI(title="Backend API", version="1.0.0")


PRODUCTS = [
    Product(id=1, name="Laptop", price=6500.0),
    Product(id=2, name="Mouse", price=600.0),
    Product(id=3, name="Keyboard", price=560.0),
]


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