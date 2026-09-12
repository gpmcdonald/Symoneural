import json, socket, subprocess, sys, time, unittest, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=subprocess.Popen([sys.executable,str(ROOT/'development/mock-control-plane/mock_server.py'),'--port','18765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(50):
            try:
                urllib.request.urlopen('http://127.0.0.1:18765/v1/health',timeout=.2); return
            except Exception: time.sleep(.05)
        raise RuntimeError('mock server failed to start')
    @classmethod
    def tearDownClass(cls): cls.p.terminate(); cls.p.wait(timeout=5)
    def j(self,path):
        with urllib.request.urlopen('http://127.0.0.1:18765'+path) as r: return r.status,json.loads(r.read())
    def test_health(self):
        status,obj=self.j('/v1/health'); self.assertEqual(status,200); self.assertEqual(obj['status'],'ok')
    def test_status(self):
        _,obj=self.j('/v1/status'); self.assertEqual(obj['mode'],'mock'); self.assertEqual(obj['api_version'],'v1')
    def test_negative_unknown_route(self):
        with self.assertRaises(urllib.error.HTTPError) as c: urllib.request.urlopen('http://127.0.0.1:18765/nope')
        self.assertEqual(c.exception.code,404)
