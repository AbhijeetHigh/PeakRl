import os
import redis

r = redis.Redis.from_url(os.environ["REDIS_URL"], decode_responses=True,
                         socket_connect_timeout=0.5, socket_timeout=0.5,)

TIL=3600
def get(code):
    try:
        return r.get(f"url:{code}")
    except redis.RedisError:
        return None

def put(code, target):
    try:
        r.set(f"url:{code}", target, ex=TIL)
    except redis.RedisError:
        pass
def drop(code):
    try:
        r.delete(f"url:{code}")
    except redis.RedisError:
        pass
