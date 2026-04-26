import httpx
from fastapi import Request, HTTPException
from Proxy_app.config import BACKEND_BASE_URL


async def forward_request(request: Request, backend_path: str, json_body=None):
    target_url = f"{BACKEND_BASE_URL}{backend_path}"

    method = request.method
    headers = dict(request.headers)

    headers.pop("host", None)
    headers.pop("content-length", None)

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            if json_body is not None:
                response = await client.request(
                    method=method,
                    url=target_url,
                    headers=headers,
                    json=json_body,
                    params=request.query_params
                )
            else:
                body = await request.body()

                response = await client.request(
                    method=method,
                    url=target_url,
                    headers=headers,
                    content=body,
                    params=request.query_params
                )

        return response

    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Backend service is unavailable"
        )

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Backend service timeout"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Bad gateway while contacting backend"
        )