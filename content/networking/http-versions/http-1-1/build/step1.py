# Step 1: a server that answers one request and hangs up.
# Run: python3 step1.py
import socket, threading

PICTURES = {"/photos/42": b"a cat", "/photos/13": b"a wolf"}

def answer(status, body):
    return f"HTTP/1.1 {status}\r\nContent-Length: {len(body)}\r\n\r\n".encode() + body

def picture(path):
    if path in PICTURES:
        return answer("200 OK", PICTURES[path])
    return answer("404 Not Found", b"no " + path.encode())

def start(handle):                              # a free port, one thread per connection
    listener = socket.create_server(("127.0.0.1", 0))
    def loop():
        while True:
            conn = listener.accept()[0]
            threading.Thread(target=handle, args=(conn,), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()
    return listener.getsockname()

def handle(conn):
    data = conn.recv(65536)                     # whatever has arrived so far
    path = data.split()[1].decode()             # GET /photos/42 HTTP/1.1
    conn.sendall(picture(path))
    conn.close()

def ask(address, first, rest=b""):
    conn = socket.create_connection(address)
    conn.sendall(first)
    reply = conn.recv(65536)                    # wait for the answer, then send the rest
    if rest:
        conn.sendall(rest)
    conn.close()
    return reply

if __name__ == "__main__":
    server = start(handle)
    request = b"GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\n\r\n"
    print("all at once: ", ask(server, request))
    print("in two parts:", ask(server, request[:12], request[12:]))
