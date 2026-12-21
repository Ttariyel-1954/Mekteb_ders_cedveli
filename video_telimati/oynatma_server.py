#!/usr/bin/env python3
"""Kiçik lokal video serveri: HTTP Range dəstəyi ilə oynatma/seek üçün."""
import os, re, sys, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8766"))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        try:
            fp = (ROOT / path.lstrip("/")).resolve()
            fp.relative_to(ROOT.resolve())
        except Exception:
            fp = None
        if path.lower().endswith(".mp4") and fp and fp.is_file():
            size = fp.stat().st_size
            rng = self.headers.get("Range")
            start, end = 0, size - 1
            if rng:
                m = re.match(r"bytes=(\d+)-(\d*)", rng)
                if m:
                    start = int(m.group(1))
                    if m.group(2):
                        end = min(int(m.group(2)), size - 1)
                if start >= size:
                    self.send_response(416)
                    self.send_header("Content-Range", f"bytes */{size}")
                    self.end_headers()
                    return
            length = end - start + 1
            self.send_response(206 if rng else 200)
            self.send_header("Content-Type", "video/mp4")
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
            self.send_header("Content-Length", str(length))
            self.end_headers()
            try:
                with fp.open("rb") as f:
                    f.seek(start)
                    left = length
                    while left > 0:
                        buf = f.read(min(131072, left))
                        if not buf:
                            break
                        self.wfile.write(buf)
                        left -= len(buf)
            except (BrokenPipeError, ConnectionResetError):
                pass
            return
        return super().do_GET()

if __name__ == "__main__":
    httpserver = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Video serveri: http://127.0.0.1:{PORT}/oynatma.html", flush=True)
    try:
        httpserver.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpserver.server_close()
