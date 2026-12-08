from collections import Counter
from pathlib import Path

# Dosyanın bulunduğu klasörü dinamik alır
LOG_PATH = Path(__file__).parent / "auth.log"

def parse_log():
    status_counts = Counter()
    failed_ips = Counter()

    # 1. auth.log dosyasını okuyoruz
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:  # Boş satırları atla
                continue

            # 2. Her log satırını ayrıştırıyoruz
            parts = line.split()
            log_dict = {}
            for part in parts:
                if "=" in part:
                    k, v = part.split("=", 1)
                    log_dict[k] = v
                else:
                    log_dict["timestamp"] = part

            status = log_dict.get("status")
            src_ip = log_dict.get("src_ip")

            # 3. SUCCESS ve FAILED sayılarını hesaplıyoruz
            if status:
                status_counts[status] += 1
            
            # 4. FAILED kaynak IP'lerini sayıyoruz
            if status == "FAILED" and src_ip:
                failed_ips[src_ip] += 1

    # 5. En çok başarısız deneme yapan IP'yi buluyoruz
    top_failed_ip = failed_ips.most_common(1)[0] if failed_ips else ("None", 0)

    # 6. Ekrana yazdırıyoruz
    print(f"Status counts: {dict(status_counts)}")
    print(f"Top failed IP: {top_failed_ip}")

if __name__ == "__main__":
    parse_log()