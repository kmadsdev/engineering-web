# The bytes of two answers, exactly as they leave step 1. Run: python3 wire.py
import socket
from step1 import start

port = start()
for title, key, body in (("without a key", "", '{"date":"2027-02-27"}'), ("Greta", "Authorization: Bearer key_duarte\r\n", '{"date":"2027-02-30"}')):
    line = socket.create_connection(("127.0.0.1", port), timeout=10)
    line.sendall(f"PATCH /v1/orders/ord_7Q2M9KX4/delivery HTTP/1.1\r\nHost: api.orchard.example\r\n{key}"
                 f"If-Match: \"8\"\r\nContent-Length: {len(body)}\r\n\r\n{body}".encode())
    answer = b"".join(iter(lambda: line.recv(4096), b"")).decode(); line.close()
    print(f"--- {title}\n{answer}")
