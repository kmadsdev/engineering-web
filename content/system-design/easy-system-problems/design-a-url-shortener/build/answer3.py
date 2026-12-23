# Exercise 3: a link dies. 410 for ever, and its name is never given out again. Run: python3 answer3.py
from step1 import number
from step2 import Window, start, talk

class Careful(Window):
    def do_GET(self):
        row = self.server.db.execute("SELECT url FROM links WHERE n = ?", (number(self.path[1:]),)).fetchone()
        if row == ("",):
            self.answer(410, None)           # the row stays, only its address is gone
        else:
            super().do_GET()

server = start()
server.RequestHandlerClass = Careful
make = lambda url: talk(server, f"POST /links HTTP/1.1\nHost: x\nContent-Length: {len(url)}\n\n{url}").split("\r\n")
ask = lambda: talk(server, "GET /D6 HTTP/1.1\nHost: x\n\n").split("\r\n")[0]
make("https://example.com/trap")
print("before:", ask())
with server.db:
    server.db.execute("UPDATE links SET url = '' WHERE n = 812")
print("after: ", ask())
print("next:  ", next(line for line in make("https://example.com/cake") if line.startswith("Location")))
