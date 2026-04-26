BACKEND_BASE_URL = "http://localhost:9000"

JWT_SECRET_KEY = "super-secret-key"
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = 30

RATE_LIMIT_WINDOW_SECONDS = 60
RATE_LIMIT_RULES = {
    "/token": 3,
    "/api/orders": 5,
    "/api/products": 10,
    "/api/health": 20,
}