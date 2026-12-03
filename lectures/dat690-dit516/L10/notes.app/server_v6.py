'''
The purpose of this server is to keep running, and server requests which can be either 
    1 - to read our json file (GET)
    2 - write in our json file (POST)
'''

# Version 6: Lets create a handler for POST 

from http.server import HTTPServer, BaseHTTPRequestHandler
import json 
from urllib.parse import parse_qs, urlparse

class NotesHandler(BaseHTTPRequestHandler):
    def do_POST(self):
            length = int(self.headers['Content-Length'])
            new_note = json.loads(self.rfile.read(length))

            with open('notes.json', 'r', encoding='utf-8') as infile:
                notes = json.load(infile)

            notes.append(new_note)

            with open('notes.json', 'w', encoding='utf-8') as outfile:
                json.dump(notes, outfile, indent=4)

            self.send_body(201, {'Content-Type': 'application/json'}, b'successfully added new data')


    def do_GET(self):               
        parsed = urlparse(self.path)
        query_dict = parse_qs(parsed.query)

        if self.path == '/':
            self.send_home_page()

        elif self.path == '/notes':
            self.send_notes_page()

        elif self.path =='/api/notes':
            self.send_json()

        elif 'id' in query_dict:
            self.send_query_results(query_dict)

        else:
            self.send_body(404, {'Header': 'header'}, b'Page not Found')

    def send_query_results(self, query_dict):
        with open('notes.json', 'r', encoding='utf-8') as infile:
            notes = json.load(infile)

        body = json.dumps(notes [ int(query_dict['id'][0]) ] ).encode()

        self.send_body(200, {'Dummy': 'dummy'}, body)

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

