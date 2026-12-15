# Case B-02: Webhook HMAC Trap

## Bug Report
Incoming webhook signature checks crash or fail on valid payloads when request bodies arrive as raw bytes.

## Reproduction
Run `pytest track-b-backend-api/02-webhook-hmac-trap` to see the failing test cases.

## Acceptance Criteria
`verify_signature(payload, secret, signature)` accepts `bytes` or `str` payloads, verifies HMAC-SHA256 hex digests safely, returns `False` for invalid or mismatched signatures, and leaves `test_solution.py` untouched.