# How long does this computer remember a connection that is over? It opens one to itself, closes it, and
# then asks for the same port again until the system gives it back. Run: python3 timewait.py
import platform, socket, time
listener = socket.socket()
listener.bind(("127.0.0.1", 0))
listener.listen(1)
closer = socket.create_connection(listener.getsockname())
other, _ = listener.accept()
address = closer.getsockname()
closer.close()                                   # the side that closes first has to remember
other.recv(1)
other.close()
start, told = time.monotonic(), False
while time.monotonic() - start < 300:
    try:
        with socket.socket() as again:
            again.bind(address)
        break
    except OSError as error:
        if not told:
            print("right after closing:", error.strerror)
        told = True
        time.sleep(0.1)
else:
    raise SystemExit("still taken after 300 s")
print(f"{platform.system()} {platform.machine()}: port free again after {time.monotonic() - start:.0f} s")
