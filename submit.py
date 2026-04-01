import hashlib
import hmac
import json
import os
from datetime import datetime, timezone

import requests
from requests.exceptions import RequestException

# Build ISO 8601 timestamp with millisecond accuracy 
now_utc = datetime.now(timezone.utc)
utc_iso = now_utc.isoformat(timespec='milliseconds')
timestamp = utc_iso.replace('+00:00', 'Z')

# Configure constants from environment variables
ENDPOINT = 'https://b12.io/apply/submission'
SIGNING_SECRET = os.environ.get('SIGNING_SECRET', '')
ACTION_RUN_LINK = os.environ.get('ACTION_RUN_LINK', '')
EMAIL = os.environ.get('EMAIL', '')
NAME = os.environ.get('NAME', '')
REPOSITORY_LINK = os.environ.get('REPOSITORY_LINK', '')
RESUME_LINK = os.environ.get('RESUME_LINK', '')

# Build JSON payload
payload = {
    'action_run_link': ACTION_RUN_LINK,
    'email': EMAIL,
    'name': NAME,
    'repository_link': REPOSITORY_LINK,
    'resume_link': RESUME_LINK,
    'timestamp': timestamp
}

# Build canonicalized UTF-8 encode payload with no extra whitespace (compact separators),
# and keys sorted alphabetically
compact_json = json.dumps(payload, sort_keys=True, separators=(',', ':'))
encoded_payload = compact_json.encode('utf-8')

# Signature header with HMAC-SHA256
encoded_secret = SIGNING_SECRET.encode('utf-8')
hmac_object = hmac.new(encoded_secret, encoded_payload, hashlib.sha256)
hex_digest = hmac_object.hexdigest()
signature_header = f'sha256={hex_digest}'
headers = {
    'Content-Type': 'application/json; charset=utf-8',
    'X-Signature-256': signature_header
}

try:
    response = requests.post(
        ENDPOINT,
        data=encoded_payload,
        headers=headers
    )
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
    res_data = response.json()
    if 'receipt' in res_data:
        print('Receipt:', res_data.get('receipt'))
except RequestException as err:
    print('Error during submission:', err)
