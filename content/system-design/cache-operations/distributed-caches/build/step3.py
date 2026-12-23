"""Step 3: three nodes share 16,384 slots. Whoever asks the wrong one is told the right one."""
import binascii
from step2 import Client, Server, Timed

def slot(key):
    key = key if isinstance(key, bytes) else key.encode()
    start = key.find(b"{")
    end = key.find(b"}", start + 1)
    if start >= 0 and end > start + 1:              # a hash tag: only the part in braces counts
        key = key[start + 1:end]
    return binascii.crc_hqx(key, 0) % 16384         # CRC16/XMODEM, as in Redis Cluster

class Node(Timed):
    def __init__(self, plan, me):
        super().__init__()
        self.plan, self.me = plan, me               # plan: slot -> number of the node, shared by all nodes

    def run(self, words):
        if len(words) > 1:
            s = slot(words[1])
            if self.plan[s] != self.me:
                return b"-MOVED %d node%d\r\n" % (s, self.plan[s])
        return super().run(words)

def share(count):                                   # equal pieces, one after the other
    return [s * count // 16384 + 1 for s in range(16384)]

class Cluster:
    """The client. It keeps its own copy of the plan and learns from every MOVED."""
    def __init__(self, ports, plan):
        self.ports, self.plan, self.lines, self.moved = ports, list(plan), {}, 0

    def ask(self, name, key, *rest):
        for _ in range(5):
            n = self.plan[slot(key)]
            if n not in self.lines:
                self.lines[n] = Client(self.ports[n])
            got = self.lines[n].ask(name, key, *rest)
            if not str(got).startswith("MOVED"):
                return got
            self.moved += 1
            _, s, node = got.split()
            self.plan[int(s)] = int(node[4:])

if __name__ == "__main__":
    plan = share(3)
    ports = {n: Server(Node(plan, n)).port for n in (1, 2, 3)}
    assert slot("123456789") == 0x31C3 % 16384      # the test value of the specification
    for key in ("sku:88121", "sku:88122", "{88121}:price", "{88121}:stock"):
        print(f"{key:14} slot {slot(key):5}  node {plan[slot(key)]} of 3")
    print("asking node 1:", Client(ports[1]).ask("GET", "sku:88121"))
    old = Cluster(ports, [1] * 16384)               # a client that believes node 1 has everything
    for n in range(300):
        old.ask("SET", f"sku:{n}", n)
    first, old.moved = old.moved, 0
    for n in range(300):
        assert old.ask("GET", f"sku:{n}") == str(n)
    print(f"300 writes with a wrong plan: {first} redirects. 300 reads after that: {old.moved}")
