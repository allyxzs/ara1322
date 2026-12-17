
"""server.py — local HTTP server, 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import audit, demo
from .web import PAGINA_HTML
PORTA_PADRAO = 13220
VERSAO = "1.0.0"

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def _json(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            data = PAGINA_HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers(); self.wfile.write(data)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1322", "porta": PORTA_PADRAO})
        elif self.path == "/api/demo":
            self._json(200, demo())
        else:
            self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/audit":
            return self._json(404, {"error": "not found"})
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            body = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, audit(body))
        except (ValueError, json.JSONDecodeError) as e:
            self._json(400, {"error": str(e)})

def make_server(port=PORTA_PADRAO):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve(port=PORTA_PADRAO):
    print(f"ARA 1322 at http://127.0.0.1:{port}/ (local only)")
    make_server(port).serve_forever()
