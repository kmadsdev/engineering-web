"""The proxy keeps a copy of its table on disk. Run: python3 step3.py, and without the copy: python3 step3.py nocopy"""
import json, os, sys, tempfile, time
from net import call, serve, show, start, until
from step2 import Control, Proxy


class CarefulProxy(Proxy):
    def __init__(self, control_port, file):
        self.file, copy = file, None
        if os.path.exists(file):
            with open(file) as f:
                copy = json.load(f)                      # yesterday's table is better than none
        super().__init__(control_port, copy)

    def take(self, new):
        if self.table and new["version"] == self.table["version"]:
            return
        self.table = new                                 # serving comes first
        if self.file == "nocopy":
            return
        try:
            with open(self.file + ".new", "w") as f:
                json.dump(new, f)
                f.flush()
                os.fsync(f.fileno())                     # on the disk before it gets its name
            os.replace(self.file + ".new", self.file)    # whole or not at all
        except OSError as e:
            print("no copy written:", e, file=sys.stderr)    # a full disk mustn't stop changes


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(CarefulProxy(int(sys.argv[2]), sys.argv[3]).answer)
    with tempfile.TemporaryDirectory() as folder:
        file = "nocopy" if "nocopy" in sys.argv else os.path.join(folder, "table.json")
        control = start("control")
        proxy = start("proxy", control.port, file)
        until(proxy.port, 1)
        show("change /cart to cart-v2", call(control.port, "PUT", "/cart", "cart-v2"))
        until(proxy.port, 2)
        while file != "nocopy" and '"version": 2' not in open(file).read():
            time.sleep(0.01)                             # the copy is written after the swap
        control.kill(); control.wait()
        print("-- the control program is dead, and now the proxy restarts")
        proxy.kill(); proxy.wait()
        proxy = start("proxy", control.port, file)
        show("version of the proxy", call(proxy.port, "GET", "/version"))
        show("GET /cart", call(proxy.port, "GET", "/cart"))
        proxy.kill(); proxy.wait()
