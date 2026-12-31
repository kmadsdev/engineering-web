# Step 3: CONNECT. Dina carries a sealed letter, but only to addresses on her list. Run: python3 step3.py
from step1 import *

ALLOWED = {"www.jeweler.example:443"}               # name and port. Everything else is refused
LOG = []

class Carrier(Machine):
    def do_CONNECT(self):
        if self.path not in ALLOWED or self.path not in INTERNET:
            LOG.append(f"{self.address()} CONNECT {self.path[:60]!r} refused")
            return self.say(403, "Dina: not on my list")
        try:
            far = connect("Dina", INTERNET[self.path])
        except OSError:
            return self.say(502, "Dina: nobody opens")
        self.close_connection = True
        with far:
            self.wfile.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
            carried = {}
            def carry(take, near, to, way):         # from here on she reads nothing
                carried[way] = 0
                try:
                    while part := take(4096):
                        carried[way] += len(part)
                        to.sendall(part)
                    to.shutdown(socket.SHUT_WR)     # one side has finished, the other may go on
                except OSError:
                    pass
            back = threading.Thread(target=carry, args=(far.recv, far, self.connection, "back"))
            back.start()
            carry(self.rfile.read1, self.connection, far, "there")
            back.join()
        LOG.append(f"{self.address()} CONNECT {self.path!r} carried {carried['there']} bytes there, {carried['back']} back")

if __name__ == "__main__":
    shop = socket.create_server(("127.0.0.1", 0))
    INTERNET["www.jeweler.example:443"] = shop.getsockname()[1]
    threading.Thread(target=jeweler, args=(shop,), daemon=True).start()
    dina = listen(Carrier)
    letter = client_hello("www.jeweler.example")
    for number, port in enumerate((443, 25), 1):
        tunnel("Lund", f"www.jeweler.example:{port}", letter, dina)
        while len(LOG) < number:                    # she writes her line after the tunnel has closed
            threading.Event().wait(0.01)
    print("\nDina's log:", *LOG, sep="\n  ")
