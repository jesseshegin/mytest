"""
Day 48 - HTTP: a web server and a client
You will learn: how web APIs work, using only the standard library.
The demo starts a server on your own computer and then talks to it.
"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BOOKS = {1: {"title": "1984"}, 2: {"title": "Emma"}}


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):                         # GET reads data
        if self.path == "/books":
            return self.reply(200, BOOKS)
        prefix, _, book_id = self.path.rpartition("/")
        if prefix == "/books" and book_id.isdecimal() and int(book_id) in BOOKS:
            return self.reply(200, BOOKS[int(book_id)])
        self.reply(404, {"error": "not found"})

    def do_POST(self):                        # POST creates data
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        if self.path != "/books":
            return self.reply(404, {"error": "not found"})
        try:
            title = json.loads(body)["title"]
        except (ValueError, KeyError, TypeError):
            return self.reply(400, {"error": "send JSON with a title"})
        book_id = max(BOOKS, default=0) + 1
        BOOKS[book_id] = {"title": title}
        self.reply(201, {"id": book_id})

    def log_message(self, *args):
        pass                                  # keep the demo output tidy


def call(method, url, data=None):
    body = None if data is None else json.dumps(data).encode()
    request = Request(url, data=body, method=method,
                      headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.load(response)
    except HTTPError as error:                # raised for 4xx and 5xx
        with error:
            return error.code, json.load(error)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)   # 0 = any free port
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    print(call("GET", f"{base}/books"))
    print(call("POST", f"{base}/books", {"title": "Dune"}))
    print(call("GET", f"{base}/books/3"))
    print(call("POST", f"{base}/books", {"wrong": 1}))
    print(call("GET", f"{base}/nope"))

    # input(f"Open {base}/books in your browser, then press Enter")
    server.shutdown()
    server.server_close()

# YOUR TURN
# 1. Uncomment the input line and look at the API in your browser.
# 2. Add do_DELETE for /books/<id>.
# 3. Rebuild this with FastAPI or Flask and compare the amount of code.
