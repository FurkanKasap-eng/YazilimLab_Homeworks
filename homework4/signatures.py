SQLI_PATTERNS = [
    "or 1=1",
    "union select",
    "'--",
    "drop table",
    "exec("
]

XSS_PATTERNS = [
    "<script",
    "javascript:",
    "onerror=",
    "onload=",
    "<img"
]

TRAVERSAL_PATTERNS = [
    "../",
    "..\\",
    "/etc/passwd",
    "boot.ini"
]

SEVERITY = {
    "SQL_INJECTION": "HIGH",
    "XSS": "HIGH",
    "PATH_TRAVERSAL": "MEDIUM"
}