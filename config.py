import os

REDIS_HOST=os.getenv("REDIS_HOST","redis")
REDIS_PORT=int(os.getenv("REDIS_PORT",6379))

RATE_LIMIT=int(os.getenv("RATE_LIMIT",10))
WINDOW_SECONDS=int(os.getenv("WINDOW_SECONDS",60))