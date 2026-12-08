import json
import csv
import re
from pathlib import Path

# Dosya yollarını homework2 klasörüne göre ayarlıyoruz
DATA = Path(__file__).parent / "datasets" / "events.jsonl"
CSV_OUT = Path(__file__).parent / "failed_events.csv"

# IP adresi biçimini kontrol eden Regex deseni
IP_RE = re.compile(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$")

def is_valid_ip(ip_str: str) -> bool:
    if not isinstance(ip_str, str):
        return False
    return bool(IP_RE.match(ip_str))

def main():
    total_events = 0
    failed_events_list = []

    if not DATA.exists():
        print(f"Hata: {DATA} dosyası bulunamadı!")
        return

    with open(DATA, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            total_events += 1
            
            # Hatalı JSON satırlarını try / except ile yakalama
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                print("Geçersiz JSON satırı atlandı.")
                continue

            # FAILED ve geçerli IP kontrolü
            status = record.get("status")
            src_ip = record.get("src_ip", "")

            if status == "FAILED" and is_valid_ip(src_ip):
                failed_events_list.append(record)

    print(f"Total events: {total_events}")
    print(f"Failed events: {len(failed_events_list)}")

    # CSV oluşturma
    fieldnames = ["timestamp", "event_id", "src_ip", "user", "status"]
    
    with open(CSV_OUT, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for event in failed_events_list:
            writer.writerow(event)

    print(f"CSV oluşturuldu: {CSV_OUT.name}")

if __name__ == "__main__":
    main()