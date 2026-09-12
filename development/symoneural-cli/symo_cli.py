#!/usr/bin/env python3
import argparse, json, urllib.request

def get(base, path):
    with urllib.request.urlopen(base.rstrip('/')+path, timeout=5) as r: return json.loads(r.read())
def stream(base):
    with urllib.request.urlopen(base.rstrip('/')+'/v1/streams/mock', timeout=10) as r:
        for raw in r:
            line=raw.decode().strip()
            if line.startswith('data: '): print(json.dumps(json.loads(line[6:]), indent=2))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--base',default='http://127.0.0.1:8765'); ap.add_argument('command',choices=['health','status','capabilities','stream']); a=ap.parse_args()
    if a.command=='stream': return stream(a.base)
    print(json.dumps(get(a.base,'/v1/'+a.command),indent=2))
if __name__=='__main__': main()
