# The bytes of a booking and of its cancellation, as Python's own HTTP client sends them. Run: python3 wire.py
import http.client
import json
import socket

def bytes_of(method, path, headers, body=None):
    ours, theirs = socket.socketpair()
    with ours, theirs:
        client = http.client.HTTPConnection("hotel.example")
        client.sock = ours
        client.request(method, path, body, headers)
        return theirs.recv(4000)

booking = json.dumps({"trip": 311, "city": "Lisbon", "night": "2026-04-17", "price": "260.00"}).encode()
for raw in (bytes_of("POST", "/bookings", {"Idempotency-Key": '"trip-311/hotel"', "Content-Type": "application/json"}, booking),
            bytes_of("DELETE", "/bookings/by-key/trip-311%2Fhotel", {})):
    print(raw.decode().replace("\r\n", "\n").rstrip())
    print(f"-- {len(raw)} bytes\n")
