import hashlib
import hmac
from app import verify_signature


def _sign(body: bytes, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()


def test_valid_bytes_payload():
    body = b'{"event":"invoice.paid","amount":1900}'
    secret = "whsec_test_secret"
    sig = _sign(body, secret)

    assert verify_signature(body, secret, sig) is True


def test_valid_string_payload():
    text = '{"event":"user.created","name":"José"}'
    secret = "whsec_test_secret"
    sig = _sign(text.encode("utf-8"), secret)

    assert verify_signature(text, secret, sig) is True


def test_invalid_signature_rejected():
    body = b'{"event":"invoice.paid"}'
    secret = "whsec_test_secret"
    wrong_sig = _sign(body, "wrong_secret")

    assert verify_signature(body, secret, wrong_sig) is False