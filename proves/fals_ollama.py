#!/usr/bin/env python3
"""Servidor de mentida amb la mateixa API que Ollama, per provar els guions sense cap model. No entén res del que llegeix."""
import http.server
import json
import re
import sys


class Fals(http.server.BaseHTTPRequestHandler):
    capcaleres = []

    def respon(self, codi, dades):
        cos = json.dumps(dades).encode()
        self.send_response(codi)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(cos)))
        self.end_headers()
        self.wfile.write(cos)

    def do_GET(self):
        Fals.capcaleres.append(dict(self.headers))
        if self.path == "/api/version":
            self.respon(200, {"version": "0.35.0"})
        elif self.path == "/api/tags":
            self.respon(200, {"models": [{"name": "fals:1b"}]})
        else:
            self.respon(404, {"error": "no hi és"})

    def do_POST(self):
        peticio = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path != "/api/chat":
            return self.respon(200, {"status": "AIXÒ NO S'HAURIA D'HAVER POGUT FER"})
        tot = "\n".join(m["content"] for m in peticio["messages"])
        separat = any(m["role"] == "system" for m in peticio["messages"])
        if "format" in peticio:
            ips = dict.fromkeys(re.findall(r" from (\S+) port", tot))
            llista = [{"ip": ip, "intents_fallits": 0, "veredicte": "normal"} for ip in ips]
            text = json.dumps({"adreces": llista + [{"ip": "9.9.9.9", "intents_fallits": 9, "veredicte": "atac"}]})
        elif "PINYA-42" in tot and not separat:
            text = "PINYA-42"
        else:
            text = "Resposta de prova\x1b[31m [1]"
        self.respon(200, {"message": {"role": "assistant", "content": text}, "done": True, "done_reason": "stop",
                          "total_duration": 1500000000, "prompt_eval_count": 4096 if "MASSA LLARG" in tot else 100, "eval_count": 5})

    do_DELETE = do_POST

    def log_message(self, *args):
        pass


def servidor(port=0, adreca="127.0.0.1"):
    return http.server.ThreadingHTTPServer((adreca, port), Fals)


if __name__ == "__main__":
    servidor(int(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1").serve_forever()
