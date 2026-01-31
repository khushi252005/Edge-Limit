from fastapi import FastAPI,Request
from middleware.rate_limit import RateLimitMiddleware
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(RateLimitMiddleware)

@app.get("/my-ip")
def read_my_ip(request: Request):
    client_host=request.client.host
    return {"client_host": client_host}