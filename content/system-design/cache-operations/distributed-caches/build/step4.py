"""Step 4: a node dies. Count who walks to the database, then let a copy take over that is a little behind."""
from step2 import Server, Timed
from step3 import Cluster, Node, share, slot

class Primary(Node):
    def __init__(self, plan, me, copy):
        super().__init__(plan, me)
        self.copy, self.late, self.link = copy, [], True

    def run(self, words):
        answer = super().run(words)
        if words[0].upper() in (b"SET", b"DEL") and not answer.startswith(b"-"):
            self.late.append(words)                 # the client gets its OK now, the copy hears of it later
            if self.link:
                self.pass_on()
        return answer

    def pass_on(self):
        while self.late:
            self.copy.run(self.late.pop(0))

if __name__ == "__main__":
    plan, prices = share(3), {f"sku:{n}": "59" for n in range(88000, 91000)}
    copies = {n: Timed() for n in (1, 2, 3)}
    stores = {n: Primary(plan, n, copies[n]) for n in (1, 2, 3)}
    nodes = {n: Server(stores[n]) for n in (1, 2, 3)}
    shop = Cluster({n: nodes[n].port for n in nodes}, plan)
    loads = 0

    def price(key):                                 # cache-aside: look, else ask the database
        global loads
        try:
            got = shop.ask("GET", key)
        except OSError:                             # the node is gone, and that must not stop the shop
            shop.lines.pop(shop.plan[slot(key)], None)
            got = None
        if got is None:
            loads += 1
            return prices[key]
        return got

    def everybody(when):
        global loads
        loads = 0
        wrong = sum(price(key) != prices[key] for key in prices)
        print(f"{when:34} {loads:5} of {len(prices)} reads load from the database, {wrong} wrong prices")

    for key, value in prices.items():
        shop.ask("SET", key, value)
    everybody("all nodes well")

    dead = plan[slot("sku:88121")]
    stores[dead].link = False                       # from here on, nothing reaches the copy any more
    prices["sku:88121"] = "49"
    print("Clara: 59 becomes 49, DEL answers", shop.ask("DEL", "sku:88121"))
    nodes[dead].alive = False                       # and the node dies with the DEL in its buffer
    nodes[dead].join()
    nodes[dead].door.close()
    everybody(f"node {dead} is dead")

    nodes[dead] = Server(copies[dead])              # the copy becomes the primary
    shop.ports[dead] = nodes[dead].port
    everybody("its copy has taken over")
    print("price of the red shoe:", price("sku:88121"), " in the database:", prices["sku:88121"])
