from http.server import HTTPServer, BaseHTTPRequestHandler
from prometheus_client import start_http_server, Gauge
import os
import threading

config_env = os.environ.get("APP_ENV", "dev")
config_loaded = Gauge('config_loaded', 'Whether config loaded successfully (1=yes, 0=no)')


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status": "healthy", "env": "%s"}' % config_env.encode())
        else:
            self.send_error(404)


if __name__ == "__main__":
    config_loaded.set(1)
    threading.Thread(target=start_http_server, args=(8000,), daemon=True).start()
    # nosec B104: container must listen on all interfaces so the Service can reach it
    HTTPServer(("0.0.0.0", 8080), HealthHandler).serve_forever()  # nosec B104
