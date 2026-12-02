"""
A simple web server which responds with "Hello, World" to all GET requests.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"Hello, World")

# Starting the server makes it listen on port 8000
# Try it out by visiting `http://localhost:8000` in a browser
if __name__ == "__main__":
    server_address = ("localhost", 8000)
    httpd = HTTPServer(server_address, HelloHandler)
    httpd.serve_forever() # method never returns!
