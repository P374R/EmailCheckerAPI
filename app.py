import dns.resolver
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Disposable Email Domain Checker API")

DISPOSABLE_DOMAINS = {
    "mailinator.com",
    "10minutemail.com",
    "10minutemail.net",
    "30minutemail.com",
    "tempmail.com",
    "guerrillamail.com",
    "yopmail.com",
    "throwaway.email",
    "dropmail.me",
    "dispostable.com",
    "getairmail.com",
    "fakeinbox.com",
    "trashmail.com",
    "sharklasers.com",
    "grr.la",
    "spam4.me",
}


def extract_domain(email: str) -> str | None:
    cleaned = email.strip().lower()
    if any(ch.isspace() for ch in cleaned):
        return None
    if cleaned.count("@") != 1:
        return None
    local_part, domain = cleaned.split("@")
    if not local_part or "." not in domain:
        return None
    return domain


def has_mx_record(domain: str) -> bool:
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return len(answers) > 0
    except Exception:
        return False


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/check")
def check_email(email: str) -> dict[str, object]:
    domain = extract_domain(email)
    if domain is None:
        raise HTTPException(status_code=400, detail="Invalid email format.")

    is_disposable = domain in DISPOSABLE_DOMAINS
    has_mx = has_mx_record(domain)
    risk_score = 100 if is_disposable else (0 if has_mx else 70)

    return {
        "email": email.strip().lower(),
        "domain": domain,
        "is_disposable": is_disposable,
        "has_mx": has_mx,
        "risk_score": risk_score,
    }