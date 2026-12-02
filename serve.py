#!/usr/bin/env python3
"""Kimit tud? statikus szerver — EGY folyamat, TÖBB porton (8061 + 8062).
Így a régi és az új URL is működik, és systemd alatt újraindul, ha elszáll."""
import functools, sys, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import pathlib

SITE = pathlib.Path(__file__).parent / "site"
PORT = [8061, 8062]

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))
    def end_headers(self):
        # ne cache-elje agresszíven a HTML-t, hogy a frissítések azonnal látszódjanak
        if self.path.endswith((".html", "/")) or "." not in self.path.split("/")[-1]:
            self.send_header("Cache-Control", "no-cache, must-revalidate")
        super().end_headers()

def indit(port):
    handler = functools.partial(Handler, directory=str(SITE))
    httpd = ThreadingHTTPServer(("0.0.0.0", port), handler)
    print(f"Kimit tud? → http://0.0.0.0:{port}  (site: {SITE})", flush=True)
    httpd.serve_forever()

if __name__ == "__main__":
    if not SITE.is_dir():
        sys.exit(f"A site mappa nem található: {SITE}")
    szalak = []
    for p in PORT:
        t = threading.Thread(target=indit, args=(p,), daemon=True)
        t.start(); szalak.append(t)
    for t in szalak:
        t.join()
