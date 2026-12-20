#!/usr/bin/env python3
"""Serve only the verified playlist over the trusted home LAN."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse
ROOT=Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/playlist.m3u":
            self.send_error(404)
            return
        try:
            body=(ROOT/"home-results"/"playlist.m3u").read_bytes()
        except OSError:
            self.send_error(503)
            return
        self.send_response(200)
        self.send_header("Content-Type","application/x-mpegURL; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--bind",default="127.0.0.1",help="Set to computer LAN IP for Apple TV access")
    p.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    print(f"Serving http://{a.bind}:{a.port}/playlist.m3u (trusted LAN only)")
    ThreadingHTTPServer((a.bind,a.port),Handler).serve_forever()
