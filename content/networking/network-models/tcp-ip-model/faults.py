# Five broken servers on this computer, and what the client's program sees. Run: python3 faults.py
import socket
import ssl
import threading


def server(answer):
    listener = socket.create_server(("127.0.0.1", 0))

    def work():
        connection, _ = listener.accept()
        with connection:
            answer(connection)
    threading.Thread(target=work, daemon=True).start()
    return listener.getsockname()[1]


def ask(port, secure=False):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=1) as link:
            if secure:
                link = ssl._create_unverified_context().wrap_socket(link)
            link.sendall(b"GET /novel HTTP/1.1\r\nHost: publisher.example\r\nConnection: close\r\n\r\n")
            data = link.recv(100)
            return data.split(b"\r\n")[0].decode() if data else "connection closed, 0 bytes"
    except socket.timeout:
        return "connected, then silence for 1 s"
    except ssl.SSLError as error:
        return "TLS error: " + str(error.reason)
    except ConnectionError as error:
        return type(error).__name__


done = threading.Event()
with socket.create_server(("127.0.0.1", 0)) as gone:  # a port that nobody listens on any more
    nobody = gone.getsockname()[1]


def silent(c): done.wait(5)
def hangs_up(c): c.recv(1000)
def plain(c): c.recv(1000), c.sendall(b"HTTP/1.1 400 Bad Request\r\n\r\n")
def broken(c): c.recv(1000), c.sendall(b"HTTP/1.1 500 Internal Server Error\r\nContent-Length: 0\r\n\r\n")


print(f"{'what is broken':38}{'what the client sees':44}works up to")
for words, port, secure, layer in (
        ("nobody listens on the port", nobody, False, "internet"),
        ("the program hangs", server(silent), False, "transport"),
        ("the program closes without a word", server(hangs_up), False, "transport"),
        ("TLS spoken to a port without TLS", server(plain), True, "transport"),
        ("the program has a bug", server(broken), False, "application")):
    print(f"{words:38}{ask(port, secure):44}{layer}")
done.set()
