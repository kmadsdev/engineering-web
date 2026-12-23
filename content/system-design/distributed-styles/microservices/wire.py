# The same question as a function call and as an HTTP call: every byte that really leaves. Run: python3 wire.py
import http.client, json, socket, threading
body = json.dumps({"item": 31007, "quantity": 1})
answer = b'{"reserved": true}'
listener = socket.create_server(("127.0.0.1", 0)); caught = []

def stand():
    door, _ = listener.accept(); data = b""
    while not data.endswith(b"}"): data += door.recv(4096)
    caught.append(data)
    reply = b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: %d\r\n\r\n" % len(answer) + answer
    caught.append(reply); door.sendall(reply); door.close()

stand_thread = threading.Thread(target=stand); stand_thread.start()
line = http.client.HTTPConnection("127.0.0.1", listener.getsockname()[1])
line.putrequest("POST", "/reserve", skip_host=True, skip_accept_encoding=True)
for name, value in (("Host", "stock"), ("Content-Type", "application/json"), ("Content-Length", str(len(body))), ("Idempotency-Key", "8001"),
                    ("traceparent", "00-e1f8c2b0a4d94c7fb3a6518e90d27c45-5a0c3f9e7b124d68-01")): line.putheader(name, value)
line.endheaders(body.encode()); line.getresponse().read(); stand_thread.join(); line.close(); listener.close()
for title, data in zip(("request", "answer"), caught):
    print(f"--- {title}: {len(data)} bytes, {len(data.split(bytes([13, 10, 13, 10]))[1])} of them JSON"); print(data.decode().replace("\r\n", "\n"))
total, plain = len(caught[0]) + len(caught[1]), 8 + 4 + 4
print(f"--- function call: 8 bytes for the product, 4 for the quantity, 4 for the answer = {plain} bytes in registers")
print(f"--- network call: {total} bytes, {total / plain:.0f} times as many, before TLS, TCP and IP add theirs")
