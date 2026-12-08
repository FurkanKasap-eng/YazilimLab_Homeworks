# Homework 3 – Mini Security Event API

## Ödevin Amacı
HTTP ve REST API mimarisini kullanarak Python ortamında hem sunucu (Server) hem de istemci (Client) yazılımı geliştirmek; status code yönetimi, JSON parsing, hata yönetimi ve CSV çıktısı üretmektir.

## Kullanılan Endpoint'ler
- `GET /api/events`: Tüm güvenlik olaylarını döndürür.
- `GET /api/events/high`: Yalnızca `high` önem derecesine sahip olayları döndürür.
- `GET /api/summary`: Önem derecelerine göre olay özetini döndürür.

## Çalıştırma Adımları

1. **Sunucuyu Başlatma (Terminal 1):**
   ```bash
   python homework3/server.py