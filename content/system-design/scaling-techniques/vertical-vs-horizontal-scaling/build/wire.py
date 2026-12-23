# The bytes of two clicks of Ines, before and after the balancer has turned. Run: python3 wire.py
import socket
from step1 import Shop, click, serve
from step3 import Balancer, start

def raw(port, request):
    with socket.create_connection(("127.0.0.1", port)) as line:
        line.sendall(request.encode())
        answer = b""
        while part := line.recv(4096):
            answer += part
    for text, mark in ((request, ">"), (answer.decode(), "<")):
        for row in text.replace("\r\n", "\n").rstrip("\n").split("\n"):
            print(mark, row)
    print()

if __name__ == "__main__":
    Balancer.fleet = start(Shop, 3)
    port = serve(Balancer)
    click(port, "GET", "/cart", "otto")
    raw(port, "POST /cart/towel HTTP/1.1\r\nHost: shop.example\r\nCookie: visitor=ines\r\nContent-Length: 0\r\n\r\n")
    raw(port, "GET /cart HTTP/1.1\r\nHost: shop.example\r\nCookie: visitor=ines\r\n\r\n")
