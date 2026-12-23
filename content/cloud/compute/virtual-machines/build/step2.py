import secrets, subprocess, sys, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

def serve(answer):                                  # answer(method, path, headers, body) -> (status, text)
    class Handler(BaseHTTPRequestHandler):
        def reply(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
            status, text = answer(self.command, self.path, self.headers, body)
            self.send_response(status)
            self.send_header("Content-Length", str(len(text)))
            self.end_headers()
            self.wfile.write(text.encode())
        do_GET = do_PUT = do_POST = reply
        def log_message(self, *args): pass
    return HTTPServer(("127.0.0.1", 0), Handler)    # port 0: the system picks a free one

def call(port, path, method="GET", headers={}, body=None):
    request = Request(f"http://127.0.0.1:{port}{path}", method=method, headers=headers,
                      data=None if body is None else body.encode())
    try:
        with urlopen(request, timeout=10) as r:
            return r.status, r.read().decode()
    except HTTPError as e:
        return e.code, e.read().decode()

def sheet(facts):                                   # the metadata service of one machine
    tokens = set()
    def answer(method, path, headers, body):
        if method == "PUT" and path == "/latest/api/token":
            token = secrets.token_hex(8)
            tokens.add(token)
            return 200, token
        if headers.get("X-aws-ec2-metadata-token") not in tokens:
            return 401, "Unauthorized"
        return (200, facts[path]) if path in facts else (404, "Not Found")
    return serve(answer)

def guest(port):                                    # what runs inside the machine at its first boot
    print("  no token:  ", call(port, "/latest/meta-data/instance-id"), flush=True)
    _, token = call(port, "/latest/api/token", "PUT")
    key = {"X-aws-ec2-metadata-token": token}
    print("  with token:", call(port, "/latest/meta-data/instance-id", headers=key), flush=True)
    for line in call(port, "/latest/user-data", headers=key)[1].splitlines():
        print("  my list:   ", line, flush=True)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        guest(int(sys.argv[1]))
    else:
        service = sheet({"/latest/meta-data/instance-id": "i-0c4e",
                         "/latest/user-data": "install checkout\nstart checkout"})
        threading.Thread(target=service.serve_forever, daemon=True).start()
        print("checkout boots", flush=True)
        subprocess.run([sys.executable, __file__, str(service.server_port)], check=True)
