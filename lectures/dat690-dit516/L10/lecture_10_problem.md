# Lecture 10 Problem: Build a Full-Stack Notes App

## 1. Backend

- Create a low-level HTTP server with `HTTPServer` and `BaseHTTPRequestHandler`.
- Handle browser requests in `do_GET()`.
- Implement basic routing with conditions on `self.path`.
- Provide a route for `/`, an HTML notes page, and a JSON notes API.
- Return correct HTTP status codes for successful and missing resources.
- Send response headers using `send_response()`, `send_header()`, and `end_headers()`.
- Send body data as a byte stream through `self.wfile.write()`.
- Set `Content-Type` correctly for plain text, HTML, and JSON.
- Calculate `Content-Length` from the encoded response body.
- Read and display request headers in the server terminal.
- Reuse response helpers for sending HTML, JSON, and errors.
- Keep browser-facing routes separate from API routes.
- Parse URL paths and query values with `urllib.parse` where required.

## 2. Frontend

- Create a home page and a separate `notes.html` page.
- Use JavaScript to request notes from the JSON API.
- Convert the JSON response into JavaScript data.
- Display notes in the browser using clear headings, lists, or cards.
- Show a useful message when notes cannot be loaded.
- Use safe text rendering for note titles and contents.
- Mention and demonstrate the frontend's JavaScript role in the application.
- Test pages in the browser and inspect requests, responses, and headers in DevTools.
- Use `curl` and a Python `requests` client to test backend responses.
- Verify client headers such as `Accept`, `User-Agent`, and custom headers.

## 3. Storage

- Store application notes in `notes.json`.
- Create valid example note objects with a stable ID, title, and content.
- Read the JSON file with the correct UTF-8 encoding.
- Convert loaded JSON data into bytes before sending it over HTTP.
- Support writing updated note data back to the JSON file.
- Keep file access separate from HTTP response formatting.
- Handle missing or invalid JSON files with a clear error response.
- Use a file path that works independently of the terminal's current directory.
