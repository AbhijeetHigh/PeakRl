import os
import redis

r = redis.Redis.from_url(os.environ["REDIS_URL"], decode_responses=True,
                         socket_connect_timeout=0.5, socket_timeout=0.5,)

ENABLED = os.environ.get("CACHE_ENABLED", "1") == "1"

TIL=3600
def get(code):
    if not ENABLED:
        return None
    try:
        return r.get(f"url:{code}")
    except redis.RedisError:
        return None

def put(code, target):
    if not ENABLED:
        return None
    try:
        r.set(f"url:{code}", target, ex=TIL)
    except redis.RedisError:
        pass
def drop(code):
    try:
        r.delete(f"url:{code}")
    except redis.RedisError:
        pass
def hit(key, window):
    try:
        p = r.pipeline()
        p.incr(key)
        p.expire(key, window, nx=True)
        p.ttl(key)
        count, _, ttl = p.execute()
        return count, ttl
    except redis.RedisError as e:
        print("redis error", e, flush=True)
        return 0, 0
