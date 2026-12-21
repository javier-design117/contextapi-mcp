#!/usr/bin/env bash
set -euo pipefail

# Add 2 London (XLON) business days across Easter weekend
curl -sS "https://api.contextapi.dev/calendar/v1/business-days/add?start_date=2026-04-02&days=2&country=GB&market=XLON" \
  -H "X-API-Key: ${CONTEXTAPI_API_KEY}" | python3 -m json.tool
