"""A body that is too large, with and without asking first. Run: python3 limits.py"""
import pathlib, socket, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from step1 import Shop
from step2 import LARGEST, Careful

class AnswersEarly(Careful):
    protocol_version = "HTTP/1.1"
    def handle_expect_100(self):                                         # the head is here, the body isn't
        if int(self.headers["Content-Length"]) > LARGEST:
            self.close_connection = True
            self.answer(413, "too large", Connection="close")
            return False
        return super().handle_expect_100()                               # sends "100 Continue"

def client(shop, size, ask):
    line = socket.create_connection(("127.0.0.1", shop.server_port), timeout=10)
    body = b"film=58204&size=10x15&note=".ljust(size, b"x")
    line.sendall((f"POST /orders HTTP/1.1\r\nHost: photos.example\r\nContent-Type: application/x-www-form-urlencoded\r\n"
                  f"Content-Length: {size}\r\nConnection: close\r\n" + "Expect: 100-continue\r\n" * ask + "\r\n").encode())
    answers, sent = line.makefile("rb"), 0
    seen = [answers.readline().decode().split(" ", 2)[1]] if ask else []
    if not ask or seen == ["100"]:
        line.sendall(body)
        sent = size
        if ask:
            answers.readline()                                           # the empty line after "100 Continue"
        seen.append(answers.readline().decode().split(" ", 2)[1])
    line.close()
    print(f"{size:9,} B  {'asks first' if ask else 'just sends':12} answers {' then '.join(seen):14} body bytes sent {sent:9,}")
    return seen, sent

if __name__ == "__main__":
    shop = Shop(AnswersEarly)
    assert client(shop, 500, True) == (["100", "201"], 500)
    assert client(shop, 900_000, False) == (["413"], 900_000)
    assert client(shop, 900_000, True) == (["413"], 0)
