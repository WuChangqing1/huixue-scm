import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from backend import service

ROOT = Path(__file__).resolve().parent

class Handler(BaseHTTPRequestHandler):
    def send(self, status, data, kind="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def response(self, status, obj):
        self.send(status, json.dumps(obj, ensure_ascii=False).encode())

    def do_GET(self):
        routes = {"/": "web/index.html", "/mobile": "mobile/index.html"}
        if self.path in routes and (ROOT / routes[self.path]).is_file():
            self.send(200, (ROOT / routes[self.path]).read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self.response(200, {"status": "ok", "version": service.VERSION})
        elif self.path == "/api/questions":
            self.response(200, service.questions())
        elif self.path == "/api/report" and service.report() is not None:
            self.response(200, service.report())
        else:
            self.response(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/grade":
            return self.response(404, {"error": "not found"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096:
                raise ValueError()
            answers = json.loads(self.rfile.read(size))
            if not isinstance(answers, dict):
                raise ValueError()
        except (ValueError, UnicodeError):
            return self.response(400, {"error": "invalid request"})
        self.response(200, {"score": service.grade(answers)})

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Huixue {service.VERSION}: http://127.0.0.1:{args.port}", flush=True)
        server.serve_forever()
