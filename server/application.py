"""Simple HTTP server and sample class for unit testing."""

import http.server
import socketserver

PORT = 8000


class TestMe:
    """Sample class for CI unit tests."""

    def take_five(self):
        """Return five."""
        return 5

    def port(self):
        """Return configured server port."""
        return PORT


if __name__ == "__main__":
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print("serving at port", PORT)
        httpd.serve_forever()
