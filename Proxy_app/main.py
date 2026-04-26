from fastapi import FastAPI, Request, Response, Depends

from Proxy_app.forwarder import forward_request
from Proxy_app.auth import verify_jwt_token, create_access_token, require_admin
from Proxy_app.rate_limiter import check_rate_limit
from Proxy_app.models import OrderRequest
from Proxy_app.sanitizer import sanitize_note
from Proxy_app.logger import logger
app = FastAPI(title="Reverse Proxy API", version="1.0.0")

@app.middleware("http")
async def log_requests(request: Request, call_next):
    client_ip = request.client.host
    method = request.method
    path = request.url.path

    logger.info(f"[REQUEST] {method} {path} from {client_ip}")

    response = await call_next(request)

    logger.info(f"[RESPONSE] {method} {path} -> {response.status_code}")

    return response


@app.post("/token")
async def generate_token(
    request: Request,
    rate_limit: bool = Depends(check_rate_limit)
):
    token = create_access_token(username="test_user", role="admin")

    return {
        "access_token": token,
        "token_type": "bearer",
        "role": "admin"
    }


@app.get("/api/health")
async def proxy_health(
    request: Request,
    rate_limit: bool = Depends(check_rate_limit)
):
    backend_response = await forward_request(request, "/health")

    return Response(
        content=backend_response.content,
        status_code=backend_response.status_code,
        media_type=backend_response.headers.get("content-type")
    )


@app.get("/api/products")
async def proxy_products(
    request: Request,
    rate_limit: bool = Depends(check_rate_limit),
    token_payload: dict = Depends(verify_jwt_token)
):
    backend_response = await forward_request(request, "/products")

    return Response(
        content=backend_response.content,
        status_code=backend_response.status_code,
        media_type=backend_response.headers.get("content-type")
    )


@app.post("/api/orders")
async def proxy_orders(
    request: Request,
    order: OrderRequest,
    rate_limit: bool = Depends(check_rate_limit),
    token_payload: dict = Depends(verify_jwt_token)
):
    require_admin(token_payload)

    sanitized_order = {
        "product_id": order.product_id,
        "quantity": order.quantity,
        "note": sanitize_note(order.note)
    }

    backend_response = await forward_request(
        request,
        "/orders",
        json_body=sanitized_order
    )

    return Response(
        content=backend_response.content,
        status_code=backend_response.status_code,
        media_type=backend_response.headers.get("content-type")
    )