import time
import json
import redis
from config import REDIS_HOST,REDIS_PORT

MAX_Tokens=10
REFILL_Rate=1
BUCKET_TTL=3600     #in seconds

# Create Redis Client

redis_client=redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

def allow_request(client_id: str)->bool:
    """True if request is allowed"""
    key=f"ratelimit:{client_id}"
    
    now=time.time()
    
    bucket_data=redis_client.get(key)
    
    if bucket_data is None:
        bucket={
            "tokens": MAX_Tokens,
            "last_refill_ts": now
        }
    else:
        bucket=json.loads(bucket_data)
        
    elapsed=now-bucket["last_refill_ts"]
    refill_tokens=elapsed*REFILL_Rate
    
    bucket["tokens"]=min(
        MAX_Tokens,
        bucket["tokens"]+refill_tokens
    )
    
    bucket["last_refill_ts"]=now
    
    if bucket["tokens"]>=1:
        bucket["tokens"]-=1
        allowed=True
    else:
        allowed=False
        
    redis_client.set(
        key,
        json.dumps(bucket),
        ex=BUCKET_TTL
    )
    
    return allowed