#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse, json, time, uuid

HERE = Path(__file__).resolve().parent

def send_json(h, obj, status=200):
    data=json.dumps(obj).encode(); h.send_response(status); h.send_header('Content-Type','application/json'); h.send_header('Content-Length',str(len(data))); h.end_headers(); h.wfile.write(data)

class H(BaseHTTPRequestHandler):
    server_version='SyMoNeuRaLMock/0.1'
    def log_message(self, fmt, *args):
        print('[mock-api]', fmt % args)
    def do_GET(self):
        if self.path == '/':
            data=(HERE/'index.html').read_bytes(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data); return
        if self.path == '/v1/health': return send_json(self, {'status':'ok','service':'symoneural-api-mock'})
        if self.path == '/v1/status': return send_json(self, {'api_version':'v1','mode':'mock','runtimes':{'symoneural-llm':'unavailable','symoneural-ravencalc':'unavailable'}})
        if self.path == '/v1/capabilities': return send_json(self, {'capabilities':[{'name':'chat','available':False,'runtime':'symoneural-llm'},{'name':'math','available':False,'runtime':'symoneural-ravencalc'}]})
        if self.path == '/v1/streams/mock':
            self.send_response(200); self.send_header('Content-Type','text/event-stream'); self.send_header('Cache-Control','no-cache'); self.end_headers(); rid=str(uuid.uuid4())
            for seq, payload in enumerate([{'type':'start'},{'type':'token','text':'SyMoNeuRaL'},{'type':'token','text':' contract stream'},{'type':'complete'}]):
                data=json.dumps({'event':payload['type'],'request_id':rid,'sequence':seq,'data':payload})
                self.wfile.write(f'data: {data}\n\n'.encode()); self.wfile.flush(); time.sleep(.04)
            return
        return send_json(self, {'code':'not_found','message':'route not found','detail':{'path':self.path}}, 404)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--host', default='127.0.0.1'); ap.add_argument('--port', type=int, default=8765); a=ap.parse_args()
    srv=ThreadingHTTPServer((a.host,a.port),H); print(f'Listening on http://{a.host}:{a.port}'); srv.serve_forever()
if __name__=='__main__': main()
