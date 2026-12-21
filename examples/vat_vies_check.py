"""Example: Live EU VIES check with syntax fallback and SHA-256 provenance receipt."""

import json
import os
import urllib.request

API_KEY = os.environ["CONTEXTAPI_API_KEY"]

req = urllib.request.Request(
    "https://api.contextapi.dev/vat/v1/vat/vies/verify",
    data=json.dumps({"vat_number": "DE123456789"}).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "X-API-Key": API_KEY,
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=15) as resp:
    result = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(result, indent=2))
