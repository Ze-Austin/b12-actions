Python script to submit a job application to B12 with GitHub Actions.

## Run Locally
```bash
uv sync
uv run python submit.py
```

## How It Works

Sends a JSON payload via POST to `https://b12.io/apply/submission` with a HMAC-SHA256 signature.

The JSON body is a canonicalized UTF-8 encoded payload with no extra whitespace (compact separators), and with keys sorted alphabetically.