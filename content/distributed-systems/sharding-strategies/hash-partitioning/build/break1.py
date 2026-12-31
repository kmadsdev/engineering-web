# Break it: a second client uses another hash. First with nodes that check the slot, then with nodes that don't.
import zlib
from step1 import SIX, node_of, slot
from step3 import Client, Node, cluster

def other_slot(key):                                # CRC-32 instead of CRC-16, also a good hash
    return zlib.crc32(key.encode()) % 16384

class OtherClient(Client):
    def ask(self, command, key, value=None):
        first = self.mine[other_slot(key)]
        answer = self.nodes[first].ask(command, key, value)
        if str(answer).startswith("MOVED"):
            return self.nodes[int(answer.split()[2])].ask(command, key, value), 2
        return answer, 1

class TrustingNode(Node):
    def ask(self, command, key, value=None):        # stores whatever comes
        if command == "SET":
            self.carts[key] = value
            return "OK"
        return self.carts.get(key, "nothing here")

if __name__ == "__main__":
    for kind in Node, TrustingNode:
        nodes = {n: kind(n, SIX) for n in SIX}
        phone, laptop = Client(nodes, SIX), OtherClient(nodes, SIX)
        for i in range(1000):
            phone.ask("SET", f"cart:{i}", "milk")
        got = [laptop.ask("GET", f"cart:{i}") for i in range(1000)]
        found = sum(answer == "milk" for answer, trips in got)
        print(f"{kind.__name__:12} carts found {found:4} of 1000, questions asked {sum(t for a, t in got)}")
    print("cart:42 is on node", node_of(slot("cart:42"), SIX), "- the laptop looks on node", node_of(other_slot("cart:42"), SIX))
    laptop.ask("SET", "cart:42", "eggs")
    print("after the laptop writes too:", {n: node.carts["cart:42"] for n, node in nodes.items() if "cart:42" in node.carts})
