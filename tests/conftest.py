import json
from http.client import HTTPConnection
from http.server import HTTPServer
from threading import Thread

import pytest

from api import booking_handler


@pytest.fixture
def start_http():
    servers = []

    def start(service):
        server = HTTPServer(("127.0.0.1", 0), booking_handler(service))
        thread = Thread(target=server.serve_forever)
        thread.start()
        servers.append((server, thread))

        def post(body, path="/bookings"):
            conn = HTTPConnection(*server.server_address, timeout=3)
            try:
                conn.request("POST", path, body, {"Content-Type": "application/json"})
                response = conn.getresponse()
                assert response.getheader("Content-Type") == "application/json"
                return response.status, json.loads(response.read())
            finally:
                conn.close()

        return post

    yield start
    for server, thread in servers:
        server.shutdown()
        thread.join()
        server.server_close()
