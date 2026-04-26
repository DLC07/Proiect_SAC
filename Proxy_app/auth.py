from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, Header
from jose import JWTError, jwt

from Proxy_app.logger import security_logger
from Proxy_app.config import JWT_SECRET_KEY, JWT_ALGORITHM, JWT_EXPIRE_MINUTES


def create_access_token(username: str, role: str = "user"):
    expire = datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRE_MINUTES)

    payload = {
        "sub": username,
        "role": role,
        "exp": expire
    }

    return jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )


def verify_jwt_token(authorization: str = Header(None)):
    if authorization is None:
        security_logger.warning("[SECURITY] Missing Authorization header")

        raise HTTPException(
            status_code=401,
            detail="Missing Authorization header"
        )

    if not authorization.startswith("Bearer "):
        security_logger.warning("[SECURITY] Invalid Authorization header format")

        raise HTTPException(
            status_code=401,
            detail="Invalid Authorization header format"
        )

    token = authorization.replace("Bearer ", "")

    try:
        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        username = payload.get("sub")
        role = payload.get("role")

        if username is None or role is None:
            security_logger.warning("[SECURITY] Invalid token payload")

            raise HTTPException(
                status_code=401,
                detail="Invalid token payload"
            )

        return payload

    except JWTError:
        security_logger.warning("[SECURITY] Invalid or expired token")

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


def require_admin(token_payload: dict):
    if token_payload.get("role") != "admin":
        username = token_payload.get("sub", "unknown")
        role = token_payload.get("role", "unknown")

        security_logger.warning(
            f"[SECURITY] Admin access denied | user={username} | role={role}"
        )

        raise HTTPException(
            status_code=403,
            detail="Admin role required"
        )

    return True