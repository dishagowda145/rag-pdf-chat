"""Redis cache for answers. Falls back to an in-memory dict if Redis is not running."""
import hashlib
import os

_memory: dict[str, str] = {}
_redis = None

try:
    import redis

    _redis = redis.Redis.from_url(
        os.getenv("REDIS_URL", "redis://localhost:6379/0"),
        decode_responses=True,
        socket_connect_timeout=1,
    )
    _redis.ping()
except Exception:
    _redis = None


def _key(doc_id: str, question: str) -> str:
    raw = f"{doc_id}:{question.strip().lower()}"
    return "rag:" + hashlib.sha256(raw.encode()).hexdigest()


def get_cached(doc_id: str, question: str):
    key = _key(doc_id, question)
    if _redis:
        return _redis.get(key)
    return _memory.get(key)


def set_cached(doc_id: str, question: str, answer: str, ttl: int = 3600) -> None:
    key = _key(doc_id, question)
    if _redis:
        _redis.setex(key, ttl, answer)
    else:
        _memory[key] = answer


def backend() -> str:
    return "redis" if _redis else "memory"
