'''
The purpose of this server is to keep running, and server requests which can be either 
    1 - to read our json file (GET)
    2 - write in our json file (POST)
'''
# Version 1: very basic server: sends a simple response with status 200 back

from http.server import HTTPServer, BaseHTTPRequestHandler

class NotesHandler(BaseHTTPRequestHandler):
    def do_GET(self):       # do not change the name of this methods 
        body = b'Hello, this is our first server program'

        # We need to do three things 
        # 1. send response status code 
        self.send_response(200)

        # 2. send response headers 
        self.send_header('Content-Type', 'text/plain')
        self.send_header('Content-Length', 10)
        self.end_headers()

        # 3. send actual data as response body 
        self.wfile.write(body)

    def send_home_page(self):
        with open('index.html', 'rb') as infile:
             body = infile.read()

        headers = {'Content-Type': 'text/plain', 
                   'Content-Length': len(body) }

    def send_body(self, status_code, headers, payload):

        self.send_response(status_code)

        for field, value in headers.items():
            self.send_header(field, value)
        self.end_headers()

        self.wfile.write(payload)



if __name__ == '__main__':
    server = HTTPServer(('localhost', 8000), NotesHandler)
    print('Listening on socket localhost:8000')
    print('The we address is http://localhost:8000')
    server.serve_forever()

