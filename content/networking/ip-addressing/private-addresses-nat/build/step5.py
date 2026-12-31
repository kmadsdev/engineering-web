# Step 5: the same book between real sockets. 80 clients, 40 ports.
# Run: python3 step5.py, or python3 step5.py quiet
import socket
import struct
import sys
import threading
import time
from select import select
from step1 import Packet
from step2 import Nat

HOME = "127.0.0.1"


def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((HOME, 0))
    return s


def wrap(end, text):                                            # 6 bytes that stand for the IP header
    return socket.inet_aton(end[0]) + struct.pack("!H", end[1]) + text


def unwrap(data):
    return (socket.inet_ntoa(data[:4]), struct.unpack("!H", data[4:6])[0]), data[6:]


def rosa(s, stop):                                              # answers: this is where you come from
    while not stop.is_set():
        if select([s], [], [], 0.05)[0]:
            source = s.recvfrom(2048)[1]
            s.sendto(b"you are %s:%d" % (source[0].encode(), source[1]), source)


def run_nat(inside, outside, target, idle, stop):
    ports = {s.getsockname()[1]: s for s in outside}
    nat = Nat(HOME, ports, idle)
    while not stop.is_set():
        for s in select([inside, *outside], [], [], 0.05)[0]:
            data, source = s.recvfrom(2048)
            if s is inside:
                if len(data) < 6 or unwrap(data)[0] != target:  # too short, or a relay to anywhere
                    continue
                sent = nat.out(Packet(source, target, unwrap(data)[1]), time.monotonic())
                if sent:                                        # otherwise: not a word
                    ports[sent.source[1]].sendto(sent.text, target)
            else:
                got = nat.back(Packet(source, s.getsockname(), data), time.monotonic())
                if got:
                    inside.sendto(wrap(got.source, got.text), got.target)


def ask(clients, door, target, patience):
    for s in clients:
        s.sendto(wrap(target, b"hello"), door)
    answers, waiting, end = {}, set(clients), time.monotonic() + patience
    while waiting and time.monotonic() < end:
        for s in select(list(waiting), [], [], 0.05)[0]:
            answers[s] = unwrap(s.recvfrom(2048)[0])[1].decode()
            waiting.discard(s)
    return answers


def crowd(clients, door, target, idle):
    clients[0].sendto(b"abc", door)                             # broken on purpose, must be ignored
    first = ask(clients, door, target, patience=1)
    print(f"{len(clients)} clients ask, {len(first)} get an answer, {len(clients) - len(first)} hear nothing for 1 s")
    print(f"Rosa saw {len(set(first.values()))} different ports, none of them a client's own:",
          not {f'you are {HOME}:{s.getsockname()[1]}' for s in clients} & set(first.values()))
    time.sleep(idle)                                            # silence: all lines are struck
    second = ask([s for s in clients if s not in first], door, target, patience=5)
    print(f"after {idle} s of silence {len(second)} of the others get through")


def quiet(client, server, door, target, idle):
    seen = ask([client], door, target, patience=5)[client]
    line = (HOME, int(seen.rsplit(":", 1)[1]))                  # the client, as Rosa sees it
    for pause in 1, idle + 0.5:
        time.sleep(pause)
        server.sendto(b"news", line)                            # no error here, whatever happens
        print(f"Rosa sends after {pause} s of silence:", "arrives" if select([client], [], [], 1)[0] else "lost, and nobody is told")
        while select([client], [], [], 0)[0]:
            client.recvfrom(2048)


if __name__ == "__main__":
    server, inside, stop = udp(), udp(), threading.Event()
    outside, clients = [udp() for _ in range(40)], [udp() for _ in range(80)]
    target, door, idle = server.getsockname(), inside.getsockname(), 3
    threads = [threading.Thread(target=rosa, args=(server, stop), daemon=True),
               threading.Thread(target=run_nat, args=(inside, outside, target, idle, stop), daemon=True)]
    for t in threads:
        t.start()
    try:
        if "quiet" in sys.argv:
            quiet(clients[0], server, door, target, idle)
        else:
            crowd(clients, door, target, idle)
    finally:
        stop.set()
        for t in threads:
            t.join(2)
        for s in (server, inside, *outside, *clients):
            s.close()
