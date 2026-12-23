"""What a look into the own table costs, and what a question to another program costs.
Run: python3 ask.py. The other program sits on the same computer, so there's no network between them."""
import os, socket, statistics, time

table = {f"/shop/{i}": f"pool-{i % 200}" for i in range(50_000)}
paths = [f"/shop/{(i * 7919) % 50_000}" for i in range(20_000)]

a, b = socket.socket(), None
a.bind(("127.0.0.1", 0)); a.listen()
if os.fork() == 0:                                       # the control program: answers questions from the same table
    c, _ = a.accept()
    c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    while q := c.recv(100):
        c.sendall(table[q.decode()].encode())
    os._exit(0)
b = socket.create_connection(a.getsockname())
b.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)


def look():
    begin = time.perf_counter()
    for p in paths:
        table.get(p)
    return (time.perf_counter() - begin) / len(paths) * 1e9


def ask():
    begin = time.perf_counter()
    for p in paths:
        b.sendall(p.encode()); b.recv(100)
    return (time.perf_counter() - begin) / len(paths) * 1e9


look(); ask()                                            # warm up
l, q = statistics.median(look() for _ in range(9)), statistics.median(ask() for _ in range(9))
print(f"look into the own table      {l:>8,.0f} ns")
print(f"ask the program next door    {q:>8,.0f} ns = {q/l:,.0f} times as long")
b.close(); os.wait()
