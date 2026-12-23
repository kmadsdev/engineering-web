"""Measure your own computer's ladder of waits. Run: python3 ladder.py   (Python 3.9+, about 5 seconds)"""
# Step 1: time one thing, many times
import os, time

def once(job):
    start = time.perf_counter_ns()
    job()
    return time.perf_counter_ns() - start

def measure(job, times):
    waits = sorted(once(job) for _ in range(times))
    return waits[times // 2], waits[times * 99 // 100]      # the middle one, and 1 in 100

rows = [("do nothing (the stopwatch)", *measure(lambda: None, 20000)),
        ("ask the kernel", *measure(os.getppid, 20000))]
for name, half, slow in rows:
    print(f"{name:28} {half:>12,} ns {slow:>12,} ns")

# Step 2: a file, from memory and then for certain
import sys, tempfile

file = tempfile.TemporaryFile(buffering=0)
page = os.urandom(4096)
file.write(page)

def read_page():
    os.pread(file.fileno(), 4096, 0)

def write_page():
    os.pwrite(file.fileno(), page, 0)

def write_for_certain():
    write_page()
    if sys.platform == "darwin":                            # on a Mac fsync() doesn't empty the drive's memory
        import fcntl
        fcntl.fcntl(file.fileno(), fcntl.F_FULLFSYNC)
    else:
        os.fsync(file.fileno())

def show(name, job, times):
    rows.append((name, *measure(job, times)))
    print(f"{name:28} {rows[-1][1]:>12,} ns {rows[-1][2]:>12,} ns")

show("read 4 KiB, in memory", read_page, 5000)
show("write 4 KiB, no promise", write_page, 5000)
show("write 4 KiB for certain", write_for_certain, 200)

# Step 3: another program on the same computer
import socket, subprocess, threading

def serve(listener, answer):                                # one thread per connection
    while True:
        conn = listener.accept()[0]
        conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        threading.Thread(target=answer, args=(conn,), daemon=True).start()

def start(answer):
    listener = socket.create_server(("127.0.0.1", 0), backlog=64)
    threading.Thread(target=serve, args=(listener, answer), daemon=True).start()
    return listener.getsockname()

def connect(address):
    conn = socket.create_connection(address)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    return conn, conn.makefile("rb")

def echo(conn):
    for line in conn.makefile("rb"):
        conn.sendall(line)

near, near_answers = connect(start(echo))

def ask_neighbor():
    near.sendall(b"salt?\n")
    near_answers.readline()

show("ask a program next door", ask_neighbor, 5000)
show("start a new program", lambda: subprocess.run(["/usr/bin/true"]), 100)

# Step 4: draw the ladder, and stretch it until the salt takes a second
import math

SALT = 1.1                                                  # ns, a hit in the nearest cache: Python can't see it

def stretched(ns):
    seconds = ns / SALT
    for size, unit in ((31_557_600, "years"), (86_400, "days"), (3_600, "hours"), (60, "minutes")):
        if seconds >= size:
            return f"{seconds / size:.1f} {unit}"
    return f"{seconds:.1f} seconds"

print()
for name, half, slow in [("the salt (nearest cache)", SALT, SALT)] + sorted(rows[1:], key=lambda row: row[1]):
    bar = "#" * max(1, round(4 * math.log10(half)))         # 4 marks more = 10 times longer
    print(f"{name:26} {bar:28} {stretched(half):>14}")

# Step 5: twenty spices from a town 23 ms away
TRIP = 0.023                                                # seconds, there and back

def far_town(conn):
    for line in conn.makefile("rb"):                        # each answer leaves TRIP after its question came
        answer = b" ".join(b"spice-" + n for n in line.split()) + b"\n"
        threading.Timer(TRIP, conn.sendall, (answer,)).start()

far_address = start(far_town)
far, far_answers = connect(far_address)

def ask(numbers, conn=far, answers=far_answers):
    conn.sendall(" ".join(map(str, numbers)).encode() + b"\n")
    return answers.readline().split()

def joao():                                                 # one spice, one trip
    return [ask([n])[0] for n in range(20)]

def nina():                                                 # one list, one trip
    return ask(range(20))

assert joao() == nina()                                     # the same twenty spices
print()
for name, cook, trips in (("Joao, one by one", joao, 20), ("Nina, one list", nina, 1)):
    ms = once(cook) / 1e6
    assert ms >= trips * TRIP * 1000 - 1                    # nobody is faster than the road
    print(f"{name:18} {trips:2} trips x {TRIP * 1000:.0f} ms = {trips * TRIP * 1000:4.0f} ms, measured {ms:4.0f} ms")
