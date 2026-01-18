import time
import redis
from functools import wraps
from flask import request, jsonify

# Connect to Redis
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def rate_limit(limit, window):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            identifier = request.remote_addr or "global"
            key = f"rate_limit:{f.__name__}:{identifier}:{limit}:{window}"
            now = int(time.time())

            r.zremrangebyscore(key, 0, now - window)

            current_count = r.zcard(key)

            if current_count >= limit:
                return jsonify({"error": "Rate limit exceeded"}), 429

            r.zadd(key, {str(now): now})
            r.expire(key, window)
            return f(*args, **kwargs)
        return wrapped
    return decorator
