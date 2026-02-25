# ==============================
# README.md
# ==============================

# Distributed Rate Limiter (FastAPI + Redis)

Production‑ready rate limiter using Redis and sliding window algorithm.

## Start Redis

docker compose up -d

## Install

pip install -r requirements.txt

## Run

uvicorn main:app --reload

## Test

curl -X POST "http://127.0.0.1:8000/check_limit?user_id=123"

## Features

- Distributed rate limiting
- Sliding window
- Redis persistence
- Horizontal scaling support

## Use Cases

- API gateway protection
- Login abuse prevention
- Microservices throttling
