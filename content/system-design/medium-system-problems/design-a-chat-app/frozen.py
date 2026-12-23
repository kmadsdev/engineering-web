# A phone that is there and doesn't read. What does the server's send() say? Run: python3 frozen.py
import os, signal, socket, time
srv = socket.create_server(("127.0.0.1", 0))
pid = os.fork()
if pid == 0:                                   # Rui's app connects, then it's frozen before it reads
    c = socket.create_connection(srv.getsockname()); time.sleep(60); os._exit(0)
conn, _ = srv.accept()
time.sleep(0.2); os.kill(pid, signal.SIGSTOP)  # the process stops, the kernel goes on
time.sleep(0.2); n = conn.send(b"Bring a cake")
os.kill(pid, signal.SIGKILL); os.waitpid(pid, 0)
print(f"send() returned {n}, no error, and the app read 0 bytes")
