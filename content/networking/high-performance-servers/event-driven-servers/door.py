# Four worker processes on one door, on this computer. Who gets 400 connections that come one after the other?
# Run: python3 door.py
import os, select, socket, subprocess, sys

def work(way, fd):
    door = socket.socket(fileno=fd); vain = 0
    if way == "panel":
        door.setblocking(False); kq = select.kqueue()
        kq.control([select.kevent(door, select.KQ_FILTER_READ, select.KQ_EV_ADD)], 0)
    print("ready", flush=True)
    while True:
        if way == "panel": kq.control(None, 1)
        try: room, _ = door.accept()
        except BlockingIOError: vain += 1; continue
        room.setblocking(True); room.sendall(f"{os.getpid()} {vain}\n".encode()); room.recv(1); room.close()

def run(way):
    door = socket.create_server(("127.0.0.1", 0), backlog=128); port = door.getsockname()[1]; os.set_inheritable(door.fileno(), True)
    kids = [subprocess.Popen([sys.executable, __file__, way, str(door.fileno())], pass_fds=[door.fileno()], stdout=subprocess.PIPE) for _ in range(4)]
    try:
        for k in kids: k.stdout.readline()
        got, vain = {k.pid: 0 for k in kids}, {k.pid: 0 for k in kids}
        for _ in range(400):
            with socket.create_connection(("127.0.0.1", port), 5) as c:
                pid, v = map(int, c.makefile().readline().split()); got[pid] += 1; vain[pid] = v
        print(f"{way:7} {str(list(got.values())):24} {str(list(vain.values()))}")
    finally:
        for k in kids: k.kill(); k.wait(); k.stdout.close()

if len(sys.argv) == 3: work(sys.argv[1], int(sys.argv[2]))
print("way     connections per worker   woken for nothing (as last reported)")
for way in "accept", "panel", "accept", "panel": run(way)
