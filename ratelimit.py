from fastapi import HTTPException, Request
import cache

def limit(name: str, max_calls: int, window: int):
    def check(request: Request):
        ip = request.client.host if request.client else "unknown"
        count, ttl = cache.hit(f"rl:{name}:{ip}", window)
        if count > max_calls:
            raise HTTPException(
                429, "to many request",
                headers={"Retry-After": str(max(ttl, 1))})
    return check
