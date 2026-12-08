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