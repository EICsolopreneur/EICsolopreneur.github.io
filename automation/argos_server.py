#!/usr/bin/env python3
"""Helyi, FOSS fordítószerver (Argos Translate / CTranslate2 alapon).
Nincs kvóta, nincs hálózat, nincs API-kulcs. A build ezt használja tartalékként.

Futtatás:  /tmp/mtvenv/bin/python automation/argos_server.py
Végpont:   POST http://127.0.0.1:8071/translate
           {"q": ["első", "második"], "from": "hu", "to": "en"}
Válasz:    {"ok": true, "ford": ["first", "second"]}
"""
import json, sys, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

PORT = 8071
_lock = threading.Lock()
_langs = None


def betolt():
    global _langs
    from argostranslate import translate
    _langs = {l.code: l for l in translate.get_installed_languages()}
    print("Argos betöltve:", sorted(_langs), flush=True)


def fordit(szovegek, forras, cel):
    """hu→de / de→hu esetén angolon keresztül láncolunk."""
    with _lock:
        if forras == cel:
            return list(szovegek)

        def egy(t):
            if forras in _langs and cel in _langs:
                tr = _langs[forras].get_translation(_langs[cel])
                if tr:
                    return tr.translate(t)
            # lánc: forras -> en -> cel
            if "en" in _langs:
                if forras != "en" and _langs[forras].get_translation(_langs["en"]):
                    t = _langs[forras].get_translation(_langs["en"]).translate(t)
                if cel != "en" and _langs["en"].get_translation(_langs[cel]):
                    t = _langs["en"].get_translation(_langs[cel]).translate(t)
                return t
            return t

        return [egy(t) for t in szovegek]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *a):
        pass

    def do_GET(self):
        if self.path == "/health":
            self._json(200, {"ok": True, "langs": sorted(_langs) if _langs else []})
        else:
            self._json(404, {"ok": False, "hiba": "not found"})

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length", "0"))
            adat = json.loads(self.rfile.read(n).decode("utf-8"))
            q = adat.get("q")
            if isinstance(q, str):
                q = [q]
            if not q:
                return self._json(400, {"ok": False, "hiba": "missing q"})
            ford = fordit(q, adat.get("from", "hu"), adat.get("to", "en"))
            self._json(200, {"ok": True, "ford": ford})
        except Exception as e:
            self._json(500, {"ok": False, "hiba": f"{type(e).__name__}: {e}"})

    def _json(self, kod, ob):
        nyers = json.dumps(ob, ensure_ascii=False).encode("utf-8")
        self.send_response(kod)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(nyers)))
        self.end_headers()
        self.wfile.write(nyers)


if __name__ == "__main__":
    betolt()
    print(f"Argos fordítószerver → http://127.0.0.1:{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
