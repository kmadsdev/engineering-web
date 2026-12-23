"""Two programs: the control plane decides, the proxy fetches its table and answers. Run: python3 step2.py"""
import json, sys, threading, time
from net import call, serve, show, start, until


class Control:
    """The office. It keeps the truth and hands out copies of it."""
    def __init__(self):
        self.table = {"version": 1, "routes": {"/cart": "cart-v1", "/pay": "pay-v1"}}

    def change(self, path, pool):
        routes = dict(self.table["routes"], **{path: pool})
        self.table = {"version": self.table["version"] + 1, "routes": routes}
        return 200, f"version {self.table['version']}"

    def answer(self, method, path, body):
        if method == "PUT":
            return self.change(path, json.loads(body))
        return 200, json.dumps(self.table)


class Proxy:
    """The crossing. It fetches the table in the background and answers from memory."""
    def __init__(self, control_port, table=None):
        self.control, self.table = control_port, table
        threading.Thread(target=self.fetch_forever, daemon=True).start()

    def fetch_forever(self):
        while True:
            status, text = call(self.control, "GET", "/table")
            if status == 200:
                self.take(json.loads(text))
            time.sleep(0.05)

    def take(self, new):
        self.table = new                                 # one assignment: a request sees old or new

    def answer(self, method, path, body):
        table = self.table                               # hold one version for this whole request
        if path == "/version":
            return 200, str(table["version"] if table else 0)
        if table is None:
            return 503, "I have no table"
        pool = table["routes"].get(path, "")             # "" if there's no such route. And if the pool is None?
        return (200, f"sent to {pool.lower()}") if pool != "" else (404, "no such route")


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(Proxy(int(sys.argv[2])).answer)
    control = start("control")
    proxy = start("proxy", control.port)
    until(proxy.port, 1)
    show("GET /cart", call(proxy.port, "GET", "/cart"))
    show("change /cart to cart-v2", call(control.port, "PUT", "/cart", "cart-v2"))
    until(proxy.port, 2)
    show("GET /cart", call(proxy.port, "GET", "/cart"))
    control.kill(); control.wait()
    print("-- the control program is dead")
    show("change /cart to cart-v3", call(control.port, "PUT", "/cart", "cart-v3"))
    good = sum(call(proxy.port, "GET", "/cart")[0] == 200 for _ in range(500))
    show("GET /cart, 500 times", (200, f"{good} of 500 answered"))
    assert good == 500
    proxy.kill()
