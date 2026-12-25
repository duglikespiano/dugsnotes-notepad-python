import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VIDEO = "video.mp4"
CHUNK = 1024 * 1024  # send at most 1 MB per range request


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_page()
        elif self.path == "/video":
            self.send_video()
        else:
            self.send_error(404)

    def send_page(self):
        html = b'<video src="/video" controls width="640"></video>'
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html)

    def send_video(self):
        size = os.path.getsize(VIDEO)

        # 1. Which bytes does the browser want?
        match = re.match(r"bytes=(\d+)-(\d*)$", self.headers.get("Range", ""))
        if match:
            start = int(match[1])
            last = int(match[2]) if match[2] else size - 1
            end = min(last, start + CHUNK - 1, size - 1)
            if start > end:
                self.send_response(416)  # that range doesn't exist
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return
        else:
            start, end = 0, size - 1  # no Range header: whole file

        # 2. Read only those bytes
        with open(VIDEO, "rb") as f:
            f.seek(start)
            data = f.read(end - start + 1)

        # 3. Send them, saying which part this is
        self.send_response(206 if match else 200)
        self.send_header("Content-Type", "video/mp4")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(len(data)))
        if match:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass  # the viewer skipped ahead or closed the page

    def log_message(self, format, *args):
        print(self.path, self.headers.get("Range"))


ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
