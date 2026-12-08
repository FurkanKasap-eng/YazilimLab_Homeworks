# Homework 4 – Mini WAF ve Web Attack Detector

## Projenin Amacı
Bu proje, HTTP isteklerini inceleyen, URL encoded girdileri çözen (decode), veriyi normalize eden ve imza tabanlı (signature-based) tespit motoru ile SQL Injection, XSS ve Path Traversal saldırılarını tespit ederek BLOCK/ALLOW kararı veren mini bir Web Application Firewall (WAF) simülasyonudur.

## Dosya Yapısı
- `test_requests.json`: En az 12 adet örnek HTTP isteği içeren test verisi.
- `normalizer.py`: URL decode, lowercasing ve boşluk temizleme işlemlerini yapan modül.
- `signatures.py`: Saldırı desenleri (patterns) ve önem seviyeleri (severity).
- `detector.py`: İmza kontrolü ve karar motoru (Detection Engine).
- `main.py`: Test verilerini okuyan, WAF analizini başlatan, CSV çıktısı ve istatistik üreten ana dosya.
- `alerts.csv`: Yalnızca BLOCK edilen zararlı isteklerin kaydedildiği rapor.

## Detection Mantığı
HTTP Request -> URL Decode -> Normalization -> Signature Engine -> Detection -> Severity -> ALLOW / BLOCK

## Severity Seçim Sebepleri
- **SQL Injection (HIGH):** Veritabanı içeriğinin sızdırılması veya manipüle edilmesi doğrudan veri kaybına ve tam sistem ihlaline yol açabileceği için `HIGH` olarak seçilmiştir.
- **XSS (HIGH):** Oturum bilgilerinin (cookie/token) çalınması veya kullanıcı adına işlem yapılması riski taşıdığı için `HIGH` belirlenmiştir.
- **Path Traversal (MEDIUM):** Yetkisiz dosya okuma riski barındırır, doğrudan sistem komutu çalıştırmasa da hassas dosya sızıntısına neden olduğu için `MEDIUM` atanmıştır.

## Test Senaryoları ve Sonuçlar
1. **Normal Request:** `/products?id=15` -> **ALLOW**
2. **SQL Injection:** `/products?id=1' OR 1=1--` -> **BLOCK (SQL_INJECTION, HIGH)**
3. **Encoded SQL Injection:** `/products?id=1%27%20OR%201%3D1--` -> **BLOCK (SQL_INJECTION, HIGH)**
4. **XSS Attack:** `/search?q=%3Cscript%3Ealert(1)%3C/script%3E` -> **BLOCK (XSS, HIGH)**
5. **Path Traversal:** `/download?file=../../secret.txt` -> **BLOCK (PATH_TRAVERSAL, MEDIUM)**

## False Positive Analizi
- **Tetikleyen Request:** `/search?q=SQL UNION SELECT tutorial`
- **Yakalayan Signature:** `union select`
- **Neden False Positive?:** Kullanıcı bir eğitim/arama sitesinde "SQL UNION SELECT tutorial" başlıklı bir makale arıyor olabilir. İstek zararsız bir metin içerse de imza doğrudan eşleştiği için hatalı bir şekilde engellenmiştir.
- **Nasıl Azaltılabilir?:**
  1. İmzaları tekil kelimeler yerine daha spesifik regex kalıplarıyla (örneğin SQL syntax context'i arayarak) tanımlamak.
  2. Sadece URL Query alanında değil, HTTP metodu ve parametre bağlamına göre risk puanlaması (Risk Scoring) uygulamak.

## Çalıştırma
```bash
python homework4/main.py