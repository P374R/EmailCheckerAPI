# Disposable Email Domain Checker

FastAPI service that checks email syntax, checks a built-in disposable domain list, queries DNS MX records, and returns a risk score.

## Features

* Reject invalid email formats with HTTP 400.
* Flag known disposable domains with `is_disposable: true` and `risk_score: 100`.
* Check DNS MX records to detect domains without mail servers.
* Expose interactive API docs at `/docs`.

## Get Started

1. Clone this repository and open the project folder:

```bash
git clone https://github.com/P374R/EmailCheckerAPI/
cd EmailCheckerAPI
```

2. Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

3. Start the server:

```bash
uvicorn app:app --reload
```

4. Open `http://127.0.0.1:8000/docs` in your browser.

## Endpoints

### `GET /health`

Confirm the service is running.

```bash
curl "http://127.0.0.1:8000/health"
```

```json
{
  "status": "ok"
}
```

### `GET /check`

Check an email address and return domain metadata and a risk score.

```bash
curl "http://127.0.0.1:8000/check?email=user@sharklasers.com"
```

```json
{
  "email": "user@sharklasers.com",
  "domain": "sharklasers.com",
  "is_disposable": true,
  "has_mx": true,
  "risk_score": 100
}
```

## Notes

* Static domain lists miss newly created disposable domains.
* DNS MX checks do not verify whether a specific mailbox exists.
* Run self-hosted on your own backend for production use.

## License

MIT License. See `LICENSE` for full terms.
