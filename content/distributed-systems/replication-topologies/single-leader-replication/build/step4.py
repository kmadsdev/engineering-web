# Step 4: L is a process of its own, and F1 reads its log over the network. Then L dies with a line that nobody has.
import atexit, json, os, re, socket, subprocess, sys, tempfile, threading
from step3 import Server as Before, newcomer

class Server(Before):
    def __init__(self, folder, name):
        super().__init__(folder, name)
        self.periods = os.path.join(folder, name + ".periods")
        self.ended, self.period = {}, 1                     # after which line each earlier period ended
        if os.path.exists(self.periods):
            with open(self.periods) as f: self.adopt(f.read())

    def adopt(self, text):
        self.ended, self.period = json.loads(text)
        with open(self.periods, "w") as f: f.write(text)

    def promote(self): self.adopt(json.dumps([{**self.ended, str(self.period): self.last}, self.period + 1]))

    def refuses(self, start, period):                       # may this follower go on from here?
        end = self.last if period == self.period else self.ended.get(str(period), -1)
        if start - 1 > end: return f"line {start - 1} of period {period} isn't in my history, which left that period after line {end}"

def serve(server, dies_at=0, trusting=False):
    changed = threading.Condition()
    def talk(conn):
        with conn, conn.makefile("rw", newline="\n") as f:
            try: text = f.readline(100)
            except (UnicodeDecodeError, OSError): return
            new = re.fullmatch(r"SET ([a-z]{1,20}) ([0-9]{1,9}\.[0-9]{2})\n", text)
            old = re.fullmatch(r"FROM ([1-9][0-9]{0,8}) PERIOD ([1-9][0-9]{0,8})\n", text)
            if new:
                with changed:
                    server.write(*new.groups())
                    f.write(f"yes, line {server.last}\n"); f.flush()
                    if server.last == dies_at: os._exit(1)  # on L's disk, confirmed, and not sent to anybody
                    changed.notify_all()
            elif old:
                sent = int(old[1]) - 1
                try:
                    why = None if trusting else server.refuses(sent + 1, int(old[2]))
                    if why: raise LookupError(why)
                    f.write(json.dumps([server.ended, server.period]) + "\n")
                    while True:
                        with changed:
                            lines = server.lines(sent + 1) if server.last > sent else []
                            sent = max(sent, server.last)
                            if not lines: changed.wait(0.2)
                        f.write("".join(lines)); f.flush()
                except LookupError as e: f.write(f"no: {e}\n")
                except OSError: pass
            else: f.write("no: SET name amount, or FROM line PERIOD number\n")
    door = socket.create_server(("127.0.0.1", 0))
    def accept():
        while True: threading.Thread(target=talk, args=(door.accept()[0],), daemon=True).start()
    threading.Thread(target=accept, daemon=True).start()
    return door.getsockname()[1]

def ask(port, text):                                        # one request, one line as the answer
    with socket.create_connection(("127.0.0.1", port), 5) as s:
        s.sendall(text.encode() + b"\n")
        return s.makefile().readline().strip()

def follow(server, port, until):                            # ask from N+1 on, and apply until line `until` is there
    with socket.create_connection(("127.0.0.1", port), 5) as s, s.makefile("rw", newline="\n") as f:
        f.write(f"FROM {server.last + 1} PERIOD {server.period}\n"); f.flush()
        first = f.readline()
        if first.startswith("no"): return first.strip()
        server.adopt(first.strip())
        while server.last < until: server.add(f.readline())
        return f"{server.name} is at {server.last}, period {server.period}"

def play(folder, trusting):
    L = subprocess.Popen([sys.executable, os.path.abspath(__file__), "leader", folder], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    atexit.register(L.kill)
    port = int(L.stdout.readline())
    F1 = Server(folder, "F1")
    print(follow(F1, port, 40))
    print("Ana pays 100.00:   L says", ask(port, "SET ana 400.00")); print(follow(F1, port, 41))
    print("Bruno pays 50.00:  L says", ask(port, "SET bruno 150.00")); L.wait(); L.stdin.close(); L.stdout.close()
    print("L is dead. F1 has", F1.last, "lines and becomes the leader:", F1.accounts)
    F1.promote(); F1.write("carl", "75.00")
    L = Server(folder, "L")
    print("L comes back with line", L.lines(42)[0].strip(), "| F1 has line", F1.lines(42)[0].strip())
    port = serve(F1, trusting=trusting)
    ask(port, "SET ana 390.00")
    answer = follow(L, port, 43); print("L asks for more:", answer)
    if answer.startswith("no"):
        os.remove(L.path)
        L = newcomer(folder, "L", F1.snapshot()); print("L is copied anew and has", L.last, "lines")
    print("L ", L.accounts); print("F1", F1.accounts); print("the same:", L.accounts == F1.accounts)

if __name__ == "__main__":
    if sys.argv[1:2] == ["leader"]:
        L = Server(sys.argv[2], "L")
        for n in range(1, 39): L.write("ana", f"{n}.00")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        print(serve(L, dies_at=42), flush=True); sys.stdin.read()   # ends when its parent is gone
    else:
        with tempfile.TemporaryDirectory() as folder: play(folder, "trusting" in sys.argv)
