import json, threading, sys
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import Handler

def smoke(version):
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        t = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.05), daemon=True); t.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            def get(path):
                with urlopen(base + path, timeout=5) as response:
                    assert response.status == 200
                    return response.read()
            assert json.loads(get("/api/health"))["version"] == version
            assert len(json.loads(get("/api/questions"))) == 2
            assert get("/")
            req = Request(base + "/api/grade", data=b'{"1":"4","2":"200"}', headers={"Content-Type":"application/json"})
            with urlopen(req, timeout=5) as res:
                assert json.load(res)["score"] == 100
            try:
                urlopen(Request(base + "/api/grade", data=b'[]'), timeout=5)
                raise AssertionError("invalid input accepted")
            except HTTPError as e:
                assert e.code == 400
            if version.startswith("2."):
                assert get("/mobile")
                assert json.loads(get("/api/report"))["average"] == 80
            print(f"HTTP smoke PASS version={version}")
        finally:
            server.shutdown(); t.join()

if __name__ == "__main__":
    smoke(sys.argv[1])
