# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import errno, ipaddress, math, socket, struct, sys
from step1 import Table
from step3 import Numbers

def one():
    for goal, targets in (100_000, 1), (100_000, 2), (1_000_000, 1):
        print(f"{goal:>9,} open connections to {targets} port(s): {math.ceil(goal / (28_232 * targets))} client address(es)")

def two(line="506433C6:01BB 210200C0:9C45 06"):
    states = {1: "ESTABLISHED", 2: "SYN_SENT", 3: "SYN_RECV", 4: "FIN_WAIT1", 5: "FIN_WAIT2", 6: "TIME_WAIT", 7: "CLOSE",
              8: "CLOSE_WAIT", 9: "LAST_ACK", 10: "LISTEN", 11: "CLOSING"}
    def end(text):
        address, port = text.split(":")
        return f"{ipaddress.ip_address(struct.pack('<I', int(address, 16)))}:{int(port, 16)}"
    local, far, state = line.split()
    print(f"{line}  =  {end(local)} <- {end(far)}  {states[int(state, 16)]}")

class HouseTable(Table):                                  # "any" is the wildcard address
    def arrive(self, src, sport, dst, dport, words, new=False):
        label = self.label(src, sport, dst, dport)
        if new and label not in self.boards and (dst, dport) not in self.desks and ("any", dport) in self.desks:
            self.boards[label] = [words]
            self.desks["any", dport].append(label)        # the label holds the real address, not "any"
            return "new board at the wildcard desk"
        return super().arrive(src, sport, dst, dport, words, new)

def three():
    t = HouseTable(); t.listen("any", 443); t.listen("Ansgar", 443)
    print("to Ansgar: ", t.arrive("Turin", 1, "Ansgar", 443, "shall we play?", new=True))
    print("to Birgit: ", t.arrive("Turin", 1, "Birgit", 443, "shall we play?", new=True))
    print("no new game:", t.arrive("Turin", 2, "Birgit", 443, "22 to 18"))

def four():
    for life in 0, 10, 60:
        pace = 30 / (life + 60)
        gap = math.ceil(1 / pace)
        n, events, refused = Numbers(), [], 0
        for now in range(0, 1200, gap):
            for end, number in [e for e in events if e[0] <= now]: n.close(end, number, "Ansgar", 443)
            events = [e for e in events if e[0] > now]
            try: events.append((now + life, n.connect(now, "Ansgar", 443)[0]))
            except OSError: refused += 1
        print(f"a game of {life:>2} s: 30 / ({life} + 60) = {pace:.2f} a second, one every {gap} s: {refused} refused in 20 minutes")
        assert refused == 0

def five():
    def desk(address, port=0):
        s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((address, port)); s.listen(8); s.settimeout(1); return s
    wide = desk("0.0.0.0"); port = wide.getsockname()[1]
    try: exact = desk("127.0.0.1", port)
    except OSError as e: return print("second server:", errno.errorcode[e.errno])
    print("second server on the same port: allowed")
    with socket.create_connection(("127.0.0.1", port), 5): print("127.0.0.1 leads to:", exact.accept()[1][0] and "the second one")

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four, "5": five}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
