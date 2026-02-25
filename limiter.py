# Rate Limiter Service using FastAPI (Fixed Window)
# ==============================
# limiter.py
# ==============================
import time
from collections import defaultdict


class RedisRateLimiter:
    def __init__(self, limit: int, window_seconds: int, redis_client):
        self.limit = limit
        self.window = window_seconds
        self.redis = redis_client

    def is_allowed(self, user_id: str):
        key = f"rate_limit:{user_id}"
        now = int(time.time())

        pipe = self.redis.pipeline()
        pipe.zremrangebyscore(key, 0, now - self.window)
        pipe.zcard(key)
        pipe.zadd(key, {str(now): now})
        pipe.expire(key, self.window)

        results = pipe.execute()
        request_count = results[1]

        if request_count < self.limit:
            remaining = self.limit - request_count - 1
            return True, remaining
        else:
            self.redis.zrem(key, str(now))
            return False, 0





# ==============================
# README.md (copy this into GitHub)
# ==============================
"""
# FastAPI Rate Limiter

Simple rate limiter allowing 5 requests per minute per user.

## Run

pip install -r requirements.txt
uvicorn main:app --reload

## Test

curl -X POST "http://127.0.0.1:8000/check_limit?user_id=123"

## Features

- Fixed window rate limiting
- FastAPI REST API
- Easy to extend with Redis

## Future Improvements

- Redis distributed limiter
- Sliding window
- Token bucket
"""
