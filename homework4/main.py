import csv
import json
from pathlib import Path
from detector import analyze_request

BASE_DIR = Path(__file__).parent
JSON_FILE = BASE_DIR / "test_requests.json"
CSV_FILE = BASE_DIR / "alerts.csv"


def main():
    if not JSON_FILE.exists():
        print(f"Hata: {JSON_FILE} bulunamadı!")
        return

    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            requests_data = json.load(f)
    except Exception as e:
        print(f"JSON okuma hatası: {e}")
        return

    stats = {
        "total": len(requests_data),
        "allowed": 0,
        "blocked": 0,
        "SQL_INJECTION": 0,
        "XSS": 0,
        "PATH_TRAVERSAL": 0
    }

    alerts = []

    print("=== MINI WAF ANALYSIS RESULTS ===\n")

    for req in requests_data:
        res = analyze_request(req)

        if res["action"] == "ALLOW":
            stats["allowed"] += 1
            print(f"[ALLOW] IP: {res['src_ip']} | URL: {res['url']}")
        else:
            stats["blocked"] += 1
            stats[res["attack"]] = stats.get(res["attack"], 0) + 1
            alerts.append(res)
            print(
                f"[BLOCK] IP: {res['src_ip']} | Attack: {res['attack']} | "
                f"Severity: {res['severity']} | URL: {res['url']}"
            )

    # CSV Raporlama
    fieldnames = ["src_ip", "method", "url", "attack", "severity", "action"]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for alert in alerts:
            writer.writerow(alert)

    print("\n=== İSTATİSTİK ÖZETİ ===")
    print(f"Toplam Request : {stats['total']}")
    print(f"Allowed        : {stats['allowed']}")
    print(f"Blocked        : {stats['blocked']}")
    print(f"SQL Injection  : {stats['SQL_INJECTION']}")
    print(f"XSS            : {stats['XSS']}")
    print(f"Path Traversal : {stats['PATH_TRAVERSAL']}")
    print(f"\nSaldırı kayıtları {CSV_FILE.name} dosyasına yazıldı.")


if __name__ == "__main__":
    main()