# Step 4: a proxy that cuts by one rule, in front of a server that cuts by the other.
# Run: python3 step4.py
import socket, threading
from step2 import Strip, by_length, read_head, server
from step3 import by_pieces

HOST = "Host: www.photos.example\r\n"
ANA = ("GET /photos/42 HTTP/1.1\r\n" + HOST + "Cookie: user=ana\r\n\r\n").encode()
LEFTOVER = b"GET /photos/13 HTTP/1.1\r\nX-Ignore: "
SILAS = ("POST /notes HTTP/1.1\r\n" + HOST + "Content-Length: 40\r\n"
         "Transfer-Encoding: chunked\r\n\r\n0\r\n\r\n").encode() + LEFTOVER

def proxy(backend, read_body):                  # everybody shares one line to the server
    line = Strip(socket.create_connection(backend))
    lock = threading.Lock()
    def forward(request):                       # one request in, one answer out
        customer = Strip(None)
        customer.left = request
        first, fields = read_head(customer)
        read_body(customer, fields)             # find the end by the proxy's own rule
        message = request[:len(request) - len(customer.left)]
        with lock:
            line.conn.sendall(message)          # passed on unchanged
            first, fields = read_head(line)
            return first, by_length(line, fields)
    return forward

if __name__ == "__main__":
    log = []
    send = proxy(server(by_pieces, log), by_length)
    print("Silas gets", send(SILAS))
    print("Ana gets  ", send(ANA))
    for first, fields, body in log:
        print("the server read:", first, fields)
