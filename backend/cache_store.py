import time
from typing import Dict, Any

class CacheStore:
    def __init__(self):
        self.cache: Dict[str, Any] = {}
        self.expiry_seconds = 3600  # 1 hour

    def get(self, key: str):
        item = self.cache.get(key)
        if not item:
            return None

        data, timestamp = item
        if time.time() - timestamp > self.expiry_seconds:
            self.cache.pop(key, None)
            return None

        return data

    def set(self, key: str, value: Any):
        self.cache[key] = (value, time.time())


cache = CacheStore()
