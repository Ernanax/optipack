"""Optional Redis cache, enabled when REDIS_URL is set."""

import hashlib
import json
import logging
import os

import redis
from redis.backoff import NoBackoff
from redis.retry import Retry

TTL_SECONDS = 3600
# Change the version when the solver or the response format changes
KEY_PREFIX = "optipack:solve:v1:"

logger = logging.getLogger("uvicorn.error")


def _connect() -> redis.Redis | None:
    url = os.getenv("REDIS_URL")
    if not url:
        return None
    # Short timeouts and no retry: a broken cache must not slow down the API
    return redis.Redis.from_url(
        url,
        socket_connect_timeout=0.5,
        socket_timeout=0.5,
        retry=Retry(NoBackoff(), 0),
    )


client = _connect()


def make_key(payload: str) -> str:
    return KEY_PREFIX + hashlib.sha256(payload.encode()).hexdigest()


def get(key: str) -> dict | None:
    if client is None:
        return None
    try:
        cached = client.get(key)
    except redis.RedisError as error:
        logger.warning("Cache read failed: %s", error)
        return None
    return None if cached is None else json.loads(cached)


def put(key: str, result: dict) -> None:
    if client is None:
        return
    try:
        client.set(key, json.dumps(result), ex=TTL_SECONDS)
    except redis.RedisError as error:
        logger.warning("Cache write failed: %s", error)
