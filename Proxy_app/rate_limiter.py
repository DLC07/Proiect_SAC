import time
from fastapi import Request, HTTPException

from Proxy_app.config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW_SECONDS


requests_store = {}


def check_rate_limit(request: Request):
    client_ip = request.client.host
    current_time = time.time()

    if client_ip not in requests_store:
        requests_store[client_ip] = []

    requests_store[client_ip] = [
        timestamp
        for timestamp in requests_store[client_ip]
        if current_time - timestamp < RATE_LIMIT_WINDOW_SECONDS
    ]

    if len(requests_store[client_ip]) >= RATE_LIMIT_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please try again later."
        )

    requests_store[client_ip].append(current_time)

    return True