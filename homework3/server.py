import json
from http.server import BaseHTTPRequestHandler, HTTPServer

EVENTS = [
    {"id": 1, "severity": "low", "type": "login"},
    {"id": 2, "severity": "high", "type": "bruteforce"},
    {"id": 3, "severity": "medium", "type": "port-scan"},
    {"id": 4, "severity": "low", "type": "file-access"},
    {"id": 5, "severity": "high", "type": "malware"},
    {"id": 6, "severity": "medium", "type": "sqli-attempt"},
    {"id": 7, "severity": "low", "type": "config-change"},
    {"id": 8, "severity": "high", "type": "suspicious-login"}
]

class RequestHandler(BaseHTTPRequestHandler):
    def _send_json_response(self, status_code: int, data: dict | list):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        response_bytes = json.dumps(data).encode("utf-8")
        self.wfile.write(response_bytes)

    def do_GET(self):
        if self.path == "/api/events":
            self._send_json_response(200, EVENTS)
        elif self.path == "/api/events/high":
            high_events = [e for e in EVENTS if e.get("severity") == "high"]
            self._send_json_response(200, high_events)
        elif self.path == "/api/summary":
            summary = {
                "total": len(EVENTS),
                "low": sum(1 for e in EVENTS if e.get("severity") == "low"),
                "medium": sum(1 for e in EVENTS if e.get("severity") == "medium"),
                "high": sum(1 for e in EVENTS if e.get("severity") == "high")
            }
            self._send_json_response(200, summary)
        else:
            self._send_json_response(404, {"error": "Endpoint not found"})

def run():
    server_address = ("127.0.0.1", 8081)
    httpd = HTTPServer(server_address, RequestHandler)
    print("API Sunucusu http://127.0.0.1:8081 adresinde çalışıyor...")
    httpd.serve_forever()

if __name__ == "__main__":
    run()