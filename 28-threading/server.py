import json
import time
import threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

messages = []  # kept in memory, lost when the server stops
lock = threading.Lock()


class MyHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):  # helper, so we don't repeat this
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # read
        if self.path == "/":
            self.send_json(200, {"message": "hi!"})
        elif self.path == "/messages":
            self.send_json(200, messages)
        elif self.path == "/slow":
            time.sleep(5)  # pretend this is heavy work
            self.send_json(200, {"message": "finally done"})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):  # create
        if self.path != "/messages":
            self.send_json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))  # how many bytes to read
        try:
            data = json.loads(self.rfile.read(length))
        except ValueError:  # body wasn't valid JSON
            self.send_json(400, {"error": "invalid JSON"})
            return
        with lock:
            new_id = len(messages) + 1
            time.sleep(0.1)  # makes the bug easy to see
            message = {"id": new_id, "data": data}
            messages.append(message)
        self.send_json(201, message)

    def do_DELETE(self):  # delete all
        if self.path != "/messages":
            self.send_json(404, {"error": "not found"})
            return
        with lock:
            messages.clear()
        self.send_json(200, {"deleted": True})


print("I am running on http://localhost:8000")
ThreadingHTTPServer(("127.0.0.1", 8000), MyHandler).serve_forever()
