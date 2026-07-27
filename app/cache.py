import time
from typing import Any

_CACHE: dict[str, tuple[float, Any]] = {}

def get_cache(key: str) -> Any | None:
    item = _CACHE.get(key)
    if not item:
        return None
    expires_at, value = item
    if time.time() >= expires_at:
        _CACHE.pop(key, None)
        return None
    return value

def set_cache(key: str, value: Any, ttl_seconds: int = 600) -> None:
    # Prevent unbounded memory growth on a free server.
    if len(_CACHE) > 200:
        oldest_keys = list(_CACHE.keys())[:50]
        for old_key in oldest_keys:
            _CACHE.pop(old_key, None)
    _CACHE[key] = (time.time() + ttl_seconds, value)
