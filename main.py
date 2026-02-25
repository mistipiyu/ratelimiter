# ==============================
# main.py
# ==============================
from fastapi import FastAPI, HTTPException
import redis
from limiter import RedisRateLimiter

app = FastAPI(title="Distributed Rate Limiter")

redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

limiter = RedisRateLimiter(
    limit=5,
    window_seconds=60,
    redis_client=redis_client
)


@app.get("/")
def home():
    return {"message": "Distributed rate limiter running"}


@app.post("/check_limit")
def check_limit(user_id: str):
    if not user_id:
        raise HTTPException(status_code=400, detail="user_id required")

    allowed, remaining = limiter.is_allowed(user_id)

    return {
        "user_id": user_id,
        "allowed": allowed,
        "remaining": remaining
    }
