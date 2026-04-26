import time
import time
from fastapi import Request, HTTPException

from Proxy_app.logger import security_logger
from Proxy_app.config import RATE_LIMIT_RULES, RATE_LIMIT_WINDOW_SECONDS


requests_store = {}


def get_rate_limit_for_path(path: str) -> int:
    return RATE_LIMIT_RULES.get(path, 5)


def check_rate_limit(request: Request):
    client_ip = request.client.host
    path = request.url.path
    current_time = time.time()

    limit = get_rate_limit_for_path(path)

    key = f"{client_ip}:{path}"

    if key not in requests_store:
        requests_store[key] = []

    requests_store[key] = [
        timestamp
        for timestamp in requests_store[key]
        if current_time - timestamp < RATE_LIMIT_WINDOW_SECONDS
    ]

    if len(requests_store[key]) >= limit:
        security_logger.warning(
            f"[SECURITY] Rate limit exceeded | ip={client_ip} | path={path}"
        )

        raise HTTPException(
            status_code=429,
            detail=f"Too many requests for {path}. Limit is {limit} requests per {RATE_LIMIT_WINDOW_SECONDS} seconds."
        )

    requests_store[key].append(current_time)

    return True