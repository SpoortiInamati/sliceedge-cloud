from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import socket
from datetime import datetime, timezone


class CloudHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            response = {
                "status": "healthy",
                "server": "cloud",
                "hostname": socket.gethostname(),
                "timestamp": datetime.now(timezone.utc).isoformat()
            }

            body = json.dumps(response).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404, "Endpoint not found")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), CloudHandler)
    print(f"Cloud server listening on port {port}")
    server.serve_forever()
