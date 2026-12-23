import json
from http.server import BaseHTTPRequestHandler


def booking_handler(service):
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/bookings":
                self.respond(404, {"error": "not_found"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 8192:
                    raise ValueError("invalid length")
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict) or not isinstance(payload.get("room"), str):
                    raise ValueError("invalid request")
                if not payload["room"].strip():
                    raise ValueError("blank room")
            except ValueError:
                self.respond(400, {"error": "invalid_request"})
                return
            self.respond(201, service.create(payload["room"]))

        def respond(self, status, payload):
            data = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    return Handler
