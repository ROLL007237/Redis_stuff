import redis
import functools
import hashlib
import pickle

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cache(ttl=30):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            key_data = (func.__module__, func.__name__, args, kwargs)
            key_bytes = pickle.dumps(key_data)
            key_hash = hashlib.sha256(key_bytes).hexdigest()
            cache_key = f"cache:{func.__name__}:{key_hash}"

            cached_result = redis_client.get(cache_key)
            if cached_result is not None:
                return pickle.loads(cached_result)

            result = func(*args, **kwargs)
            redis_client.setex(cache_key, ttl, pickle.dumps(result))
            return result
        return wrapper
    return decorator
