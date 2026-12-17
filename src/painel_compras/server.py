
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, panel
from .web import PAGINA
class Handler(BaseHTTPRequestHandler):
    def _send(self,code,ctype,body):
        data=body.encode("utf-8"); self.send_response(code)
        self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,"text/html; charset=utf-8",PAGINA)
        elif self.path=="/api/health": self._send(200,"application/json",json.dumps({"ok":True,"agente":"ara1242","porta":12420}))
        elif self.path=="/api/demo": self._send(200,"application/json",json.dumps(demo()))
        else: self._send(404,"application/json",json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/panel": return self._send(404,"application/json",json.dumps({"error":"not found"}))
        try:
            body=self.rfile.read(int(self.headers.get("Content-Length",0)))
            self._send(200,"application/json",json.dumps(panel(json.loads(body))))
        except Exception as e: self._send(400,"application/json",json.dumps({"error":str(e)}))
    def log_message(self,*a): pass
def serve(port=12420):
    print(f"ARA 1242 at http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1",port),Handler).serve_forever()
