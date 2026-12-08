from normalizer import normalize
from signatures import (
    SQLI_PATTERNS,
    XSS_PATTERNS,
    TRAVERSAL_PATTERNS,
    SEVERITY
)


def contains_pattern(value: str, patterns: list) -> bool:
    normalized = normalize(value)
    for pattern in patterns:
        if pattern in normalized:
            return True
    return False


def detect_sqli(value: str) -> bool:
    return contains_pattern(value, SQLI_PATTERNS)


def detect_xss(value: str) -> bool:
    return contains_pattern(value, XSS_PATTERNS)


def detect_traversal(value: str) -> bool:
    return contains_pattern(value, TRAVERSAL_PATTERNS)


def detect_attack(value: str):
    if detect_sqli(value):
        return "SQL_INJECTION"
    if detect_xss(value):
        return "XSS"
    if detect_traversal(value):
        return "PATH_TRAVERSAL"
    return None


def analyze_request(request: dict) -> dict:
    # Hatalı/Eksik Veri Yönetimi
    if not isinstance(request, dict):
        return {
            "src_ip": "UNKNOWN",
            "method": "UNKNOWN",
            "url": "",
            "attack": "NONE",
            "severity": "NONE",
            "action": "ALLOW"
        }

    src_ip = request.get("src_ip", "UNKNOWN")
    method = request.get("method", "UNKNOWN")
    url = request.get("url", "")

    attack = detect_attack(url)

    if not attack:
        return {
            "src_ip": src_ip,
            "method": method,
            "url": url,
            "attack": "NONE",
            "severity": "NONE",
            "action": "ALLOW"
        }

    return {
        "src_ip": src_ip,
        "method": method,
        "url": url,
        "attack": attack,
        "severity": SEVERITY.get(attack, "LOW"),
        "action": "BLOCK"
    }