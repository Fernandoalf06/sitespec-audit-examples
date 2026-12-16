#!/usr/bin/env bash
set -euo pipefail

# Copy X-RapidAPI-Key and X-RapidAPI-Host from your RapidAPI Hub endpoint snippet:
# https://rapidapi.com/Fernandoalf06/api/sitespec-audit
RAPIDAPI_KEY="${RAPIDAPI_KEY:?Set RAPIDAPI_KEY first}"
RAPIDAPI_HOST="${RAPIDAPI_HOST:-sitespec-audit.p.rapidapi.com}"
TARGET_URL="${1:-https://cloudflare.com}"

echo "== Health Check =="
curl -sS "https://${RAPIDAPI_HOST}/v1/health" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${RAPIDAPI_HOST}"
echo ""

echo "== Full Audit (${TARGET_URL}) =="
curl -sS --get "https://${RAPIDAPI_HOST}/v1/audit/full" \
  --data-urlencode "url=${TARGET_URL}" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ${RAPIDAPI_HOST}"
echo ""
