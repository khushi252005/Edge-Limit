from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from limiter.token_bucket import allow_request

class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request:Request, call_next):
        client_id=request.client.host
        allowed=allow_request(client_id)
        if not allowed:
            return JSONResponse(
                status_code=429,
                content={"detail":"Too many requests"}
            )
        response=await call_next(request)
        return response