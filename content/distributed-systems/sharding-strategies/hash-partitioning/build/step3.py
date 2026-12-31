# Step 3: nodes that store carts and check the slot, and a client that still has the old list.
from step1 import SIX, node_of, slot
from step2 import SEVEN

class Node:
    def __init__(self, number, the_list):
        self.number, self.the_list, self.carts = number, the_list, {}

    def ask(self, command, key, value=None):
        owner = node_of(slot(key), self.the_list)
        if owner != self.number:                    # not my slot: say who has it
            return f"MOVED {slot(key)} {owner}"
        if command == "SET":
            self.carts[key] = value
            return "OK"
        return self.carts.get(key, "nothing here")

class Client:
    def __init__(self, nodes, the_list):
        self.nodes = nodes                          # its own copy of the list: slot -> node
        self.mine = {s: n for n, slots in the_list.items() for s in slots}

    def ask(self, command, key, value=None):
        asked = [self.mine[slot(key)]]
        answer = self.nodes[asked[0]].ask(command, key, value)
        while str(answer).startswith("MOVED"):
            _, s, n = answer.split()
            self.mine[int(s)] = int(n)              # correct one line of the list
            asked.append(int(n))
            answer = self.nodes[int(n)].ask(command, key, value)
        return answer, asked

def cluster(the_list):
    return {n: Node(n, the_list) for n in the_list}

def switch(nodes, new_list):                        # copy the carts of the moved slots, then change the list
    for n in new_list:
        nodes.setdefault(n, Node(n, new_list))
    carried = 0
    for node in list(nodes.values()):
        for key in list(node.carts):
            owner = node_of(slot(key), new_list)
            if owner != node.number:
                nodes[owner].carts[key] = node.carts.pop(key)
                carried += 1
        node.the_list = new_list
    return carried

if __name__ == "__main__":
    nodes = cluster(SIX)
    phone, laptop = Client(nodes, SIX), Client(nodes, SIX)
    for i in range(1000):
        phone.ask("SET", f"cart:{i}", f"things of {i}")
    print("carts per node:", *[len(n.carts) for n in nodes.values()])
    print("carried to node 7:", switch(nodes, SEVEN), "of 1000")
    for key in "cart:42", "cart:53", "cart:53":
        answer, asked = laptop.ask("GET", key)
        print(f"laptop: GET {key} -> asks node {', then '.join(map(str, asked))} -> {answer}")
    assert all(laptop.ask("GET", f"cart:{i}")[0] == f"things of {i}" for i in range(1000))
    print("all 1000 carts found with the old list")
