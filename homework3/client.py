import csv
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

URL = "http://127.0.0.1:8081/api/events"
CSV_OUT = Path(__file__).parent / "high_events.csv"


def main():
    try:
        with urlopen(URL, timeout=3) as response:
            if response.status == 200:
                print("API bağlantısı başarılı.")

            body = response.read().decode("utf-8")
            events = json.loads(body)

            total_events = len(events)
            counts = {"low": 0, "medium": 0, "high": 0}
            high_events = []

            for ev in events:
                sev = ev.get("severity", "").lower()
                if sev in counts:
                    counts[sev] += 1
                if sev == "high":
                    high_events.append(ev)

            print(f"Toplam olay: {total_events}")
            print("Severity dağılımı:")
            print(f"LOW    : {counts['low']}")
            print(f"MEDIUM : {counts['medium']}")
            print(f"HIGH   : {counts['high']}\n")

            print("HIGH SEVERITY EVENTS")
            for h in high_events:
                print(f"ID: {h.get('id')} | Type: {h.get('type')}")

            fieldnames = ["id", "severity", "type"]
            with open(CSV_OUT, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f, fieldnames=fieldnames, extrasaction="ignore"
                )
                writer.writeheader()
                for h in high_events:
                    writer.writerow(h)

            print(f"\nCSV oluşturuldu: {CSV_OUT.name}")

    except HTTPError as e:
        print(f"HTTP hatası: {e.code}")
    except URLError:
        print("API sunucusuna bağlanılamadı.")
    except json.JSONDecodeError:
        print("Geçersiz JSON yanıtı alındı.")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")


if __name__ == "__main__":
    main()