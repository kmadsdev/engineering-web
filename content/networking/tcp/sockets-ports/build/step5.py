# Step 5: two programs listen on one port with SO_REUSEPORT. Who gets the connections?
# Run: python3 step5.py
import socket, subprocess, sys

CHILD = """
import socket, sys
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
s.bind(("127.0.0.1", int(sys.argv[2]))); s.listen(64)
print("ready", flush=True)
while True:
    c, _ = s.accept(); c.sendall(sys.argv[1].encode()); c.close()
"""
hold = socket.socket(); hold.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
hold.bind(("127.0.0.1", 0)); port = hold.getsockname()[1]          # bound, but it never listens
workers = []
try:
    for name in "AB":
        w = subprocess.Popen([sys.executable, "-c", CHILD, name, str(port)], stdout=subprocess.PIPE, text=True)
        workers.append(w); w.stdout.readline()                     # wait until it listens
    got = {"A": 0, "B": 0}
    for _ in range(200):
        with socket.create_connection(("127.0.0.1", port), 5) as c: got[c.recv(1).decode()] += 1
    print("200 connections:", got)
    workers[1].kill(); workers[1].wait()
    with socket.create_connection(("127.0.0.1", port), 5) as c: print("after the end of B:", c.recv(1).decode())
finally:
    for w in workers: w.kill(); w.wait(); w.stdout.close()
    hold.close()
