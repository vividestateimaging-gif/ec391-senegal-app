#!/usr/bin/env bash
# Resumable download of CEPII BACI HS02 V202601.
# Each curl call resumes from the current file size (-C -). No curl-internal --retry: on retry curl
# truncates the file back to the offset it started from, which lost progress in the first attempt.
# The outer loop does the retrying instead, so every retry resumes from the bytes already on disk.
set -u
URL="https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip"
OUT="$1"
EXPECTED=2052524848
for attempt in $(seq 1 200); do
  have=$( [ -f "$OUT" ] && stat -c %s "$OUT" || echo 0 )
  if [ "$have" -eq "$EXPECTED" ]; then echo "DONE size=$have"; exit 0; fi
  if [ "$have" -gt "$EXPECTED" ]; then echo "ERROR file larger than expected: $have"; exit 2; fi
  echo "$(date -u +%FT%TZ) attempt=$attempt have=$have"
  curl -sS -L -C - --connect-timeout 30 --speed-limit 20000 --speed-time 120 -o "$OUT" "$URL"
  echo "curl exit=$?"
  sleep 5
done
have=$( [ -f "$OUT" ] && stat -c %s "$OUT" || echo 0 )
echo "GAVE UP size=$have"; exit 1
