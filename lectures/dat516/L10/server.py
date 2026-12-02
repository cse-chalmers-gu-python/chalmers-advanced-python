"""
Use this as a starting point when live-coding in class.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("🟠", self.command, self.path)
        query_params = parse_qs(urlparse(self.path).query)
        print("🔵", query_params)

        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        body = "hi"

        self.wfile.write(bytes(body, encoding="utf-8"))

if __name__ == "__main__":
    server_address = ("localhost", 8000)
    httpd = HTTPServer(server_address, Handler)
    print(f"Listening on {server_address}...")
    httpd.serve_forever()
