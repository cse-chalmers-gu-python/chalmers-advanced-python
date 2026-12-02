"""
Completed version of the Nobel web server,
which allows us to query the Nobel laureate data.
"""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, SimpleHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from typing import TypedDict, Literal

# TypeDict for our Nobel data
class Person(TypedDict):
    name: str
    gender: Literal["male"] | Literal["female"]
    prize: str
    year: int
    birth: int
    death: int | None
    country: str

# Load data from file (JSON) into memory (Python object)
import json
with open("../nobel.json") as file:
    data: list[Person] = json.load(file)

# The server request handler
class NobelQueryHandler(BaseHTTPRequestHandler):
    def do_GET(self):

        # http://localhost:8000/
        if self.path == "/":
            self.send_response(HTTPStatus.OK)
            self.end_headers()
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())

        # http://localhost:8000/search?q=Selma
        elif self.path.startswith("/search"):
            
            # Parse URL query string
            purl = urlparse(self.path)
            params = parse_qs(purl.query)
            if q := params.get("q"):

                # Use q value from query string to perform search
                results = [ result for result in data if q[0] in result["name"] ]
                with open("results.html", "r") as f:
                    template = f.read()
                    template = template.replace(
                        "{{RESULTS}}",
                        "".join(
                            f"<li>{r['name']} ({r['prize']}, {r['year']})</li>" for r in results
                        )
                    )
                    self.send_response(HTTPStatus.OK)
                    self.send_header('Content-type', 'text/html; charset=utf-8')
                    self.end_headers()
                    self.wfile.write(bytes(template, encoding="utf-8"))
            else:
                # Missing q value, respond with code 400
                self.send_error(HTTPStatus.BAD_REQUEST)

        # Catch-all, respond with code 404
        else:
            self.send_error(HTTPStatus.NOT_FOUND)

# Server will listen for requests at `http://localhost:8000/`
if __name__ == "__main__":
    server_address = ("localhost", 8000)
    httpd = HTTPServer(server_address, NobelQueryHandler)
    print(f"Listening on {server_address}...")
    try:
        httpd.serve_forever() # this will never terminate!
    except KeyboardInterrupt:
        print("Closing server...")
