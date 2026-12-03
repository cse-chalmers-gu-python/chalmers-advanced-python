'''
The purpose of this server is to keep running, and server requests which can be either 
    1 - to read our json file (GET)
    2 - write in our json file (POST)
'''

# Version 4: we introduce API  

from http.server import HTTPServer, BaseHTTPRequestHandler
import json 

class NotesHandler(BaseHTTPRequestHandler):
    def do_GET(self):               
        if self.path == '/':
            self.send_home_page()

        elif self.path == '/notes':
            self.send_notes_page()

        elif self.path =='/api/notes':
            self.send_json()

        else:
            self.send_body(404, {'Header': 'header'}, b'Page not Found')

    def send_json(self):
        with open('notes.json', 'r', encoding='utf-8') as infile:
            notes = json.load(infile)

        body = json.dumps(notes).encode()

        headers = {'Content-Type': 'text/html', 
                   'Content-Length': len(body) }        

        

        self.send_body(200, headers, body)


    def send_notes_page(self):
        with open('notes.html', 'rb') as infile:
            body = infile.read() 

        headers = {'Content-Type': 'text/html', 
                   'Content-Length': len(body) }

        self.send_body(200, headers, body)

    def send_home_page(self):
        with open('index.html', 'rb') as infile:
             body = infile.read()

        headers = {'Content-Type': 'text/html', 
                   'Content-Length': len(body) }

        self.send_body(200, headers, body)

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

