import hashlib
import hmac


def verify_signature(payload: bytes | str, secret: str, signature: str) -> bool:
    """Verify an HMAC-SHA256 hex signature for a webhook payload."""
    # BUG: Assumes payload is always a str and crashes on bytes payloads
    body = payload.encode("utf-8")
    expected = hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)