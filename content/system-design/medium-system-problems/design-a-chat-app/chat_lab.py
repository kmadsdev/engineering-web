# Three experiments for "Design a Chat App". Python 3.9+, standard library. Run: python3 chat_lab.py
import os, random, signal, socket, sqlite3, time

def ack_is_not_delivery():
    srv = socket.create_server(("127.0.0.1", 0))
    pid = os.fork()
    if pid == 0:                                   # Rui's app: connects, then is frozen before it reads
        c = socket.create_connection(srv.getsockname()); time.sleep(60); os._exit(0)
    conn, _ = srv.accept()
    time.sleep(0.2); os.kill(pid, signal.SIGSTOP)  # the process stops, the kernel goes on
    time.sleep(0.2); n = conn.send(b"On my way")
    os.kill(pid, signal.SIGKILL); os.waitpid(pid, 0)
    print(f"1. receiver frozen: send() returned {n}, no error, and the app read 0 bytes")

def deliver(dedupe, order, loss=0.10, n=10_000, seed=7):
    """Ana retries until she sees an ack. Each frame and each ack is lost with `loss`."""
    r = random.Random(seed); db = sqlite3.connect(":memory:")
    db.execute("create table seen(device text, client_id int, seq int, primary key(device, client_id))")
    seq, sent, arrivals = 0, 0, []
    for cid in range(n):
        while True:
            sent += 1
            if r.random() < loss: continue         # the frame got lost
            row = db.execute("select seq from seen where device='ana.0' and client_id=?", (cid,)).fetchone()
            if row is None or not dedupe:
                seq += 1
                if row is None: db.execute("insert into seen values('ana.0',?,?)", (cid, seq))
                arrivals.append((seq + r.expovariate(1 / 3), seq, cid))   # network delay, in message gaps
            if r.random() >= loss: break           # the ack came through
    screen = [(s, c) for _, s, c in sorted(arrivals)]
    if order: screen.sort()                        # Rui's phone sorts by sequence number
    lost = n - len({c for _, c in screen}); double = len(screen) - n
    wrong = sum(a[1] > b[1] for a, b in zip(screen, screen[1:]))
    print(f"   dedupe={dedupe!s:5} sort by seq={order!s:5}  frames={sent}  lost={lost}  twice={double}  out of order={wrong}")

def storm(clients=33_333_333, gateways=100, capacity=10_000):
    """Reconnects per gateway and second after a region dies, for three client policies."""
    per = clients // gateways
    for name, window in (("all in the first second", 1), ("random in 30 s", 30), ("random in 120 s", 120)):
        r = random.Random(1); arr = [0] * window
        for _ in range(per): arr[int(r.random() * window)] += 1
        backlog, worst, t = 0, 0, 0
        while t < window or backlog:
            backlog = max(0, backlog + (arr[t] if t < window else 0) - capacity)
            worst = max(worst, backlog); t += 1
        print(f"   {name:24} peak {max(arr):7,}/s per gateway  longest queue {worst:7,}  all back after {t:3} s")

if __name__ == "__main__":
    ack_is_not_delivery()
    print("2. 10,000 messages, 10 % of frames and of acks lost")
    deliver(False, False); deliver(True, False); deliver(True, True)
    print("3. 33.3 M phones return to 100 gateways, 10,000 handshakes/s each")
    storm()
