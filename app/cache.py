"""In-memory cache with TTL support."""
import time
import hashlib
import json
from functools import wraps
from threading import Lock


class CacheEntry:
    def __init__(self, value, expires_at):
        self.value = value
        self.expires_at = expires_at
        self.hits = 0


class InMemoryCache:
    """Thread-safe cache with automatic expiration."""
    
    def __init__(self, default_ttl_seconds=300):
        self._cache = {}
        self._lock = Lock()
        self._default_ttl = default_ttl_seconds
        self._hits = 0
        self._misses = 0
    
    def get(self, key):
        with self._lock:
            entry = self._cache.get(key)
            if entry is None:
                self._misses += 1
                return None
            
            if time.time() > entry.expires_at:
                del self._cache[key]
                self._misses += 1
                return None
            
            entry.hits += 1
            self._hits += 1
            return entry.value
    
    def set(self, key, value, ttl_seconds=None):
        ttl = ttl_seconds if ttl_seconds is not None else self._default_ttl
        with self._lock:
            self._cache[key] = CacheEntry(value, time.time() + ttl)
    
    def delete(self, key):
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
            return False
    
    def clear(self):
        with self._lock:
            self._cache.clear()
            self._hits = 0
            self._misses = 0
    
    def get_stats(self):
        with self._lock:
            total = self._hits + self._misses
            hit_rate = (self._hits / total * 100) if total > 0 else 0
            return {
                "size": len(self._cache),
                "hits": self._hits,
                "misses": self._misses,
                "hit_rate_percent": round(hit_rate, 2)
            }


# Global cache instance
_cache = InMemoryCache(default_ttl_seconds=300)


def get_cache():
    return _cache


def cached(ttl_seconds=300, key_prefix=""):
    """Decorator to cache function results."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            cache = get_cache()
            
            func_name = f"{key_prefix}:{func.__name__}" if key_prefix else func.__name__
            key_data = json.dumps({
                "func": func_name,
                "args": args[1:] if args else [],
                "kwargs": kwargs
            }, sort_keys=True, default=str)
            cache_key = hashlib.md5(key_data.encode()).hexdigest()
            
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            result = func(*args, **kwargs)
            cache.set(cache_key, result, ttl_seconds)
            return result
        return wrapper
    return decorator
