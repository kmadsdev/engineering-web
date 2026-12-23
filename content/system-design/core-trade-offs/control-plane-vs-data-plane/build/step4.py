"""Four proxies, one change with an empty field.
Run: python3 step4.py (nobody checks), step4.py stages (one proxy first), step4.py check (each proxy checks)"""
import json, os, sys, tempfile, time
from net import call, serve, show, start
from step2 import Control
from step3 import CarefulProxy

FLEET = 4


class StagedControl(Control):
    """Proxy 0 gets a new version first. The others get it when somebody says GO."""
    def __init__(self, mode):
        super().__init__()
        self.mode, self.released = mode, self.table

    def answer(self, method, path, body):
        if path == "/go":
            self.released = self.table
            return 200, f"version {self.table['version']} for everybody"
        if method == "GET" and self.mode == "stages" and path != "/table/0":
            return 200, json.dumps(self.released)
        return super().answer(method, path, body)


class CheckingProxy(CarefulProxy):
    def __init__(self, control_port, file, number, mode):
        self.path, self.mode, self.refused = f"/table/{number}", mode, 0
        super().__init__(control_port, file)

    def fetch_forever(self):
        while True:
            status, text = call(self.control, "GET", self.path)
            if status == 200:
                new = json.loads(text)
                bad = [p for p, pool in new["routes"].items() if not isinstance(pool, str) or not pool]
                if self.mode == "check" and bad:
                    self.refused = new["version"]        # keep the last good one, and say so
                else:
                    self.take(new)
            time.sleep(0.05)

    def answer(self, method, path, body):
        if path == "/seen":
            return 200, f"{max(self.table['version'], self.refused) if self.table else 0}"
        if path == "/state":
            return 200, f"runs {self.table['version']}" + (f", refused {self.refused}" if self.refused else "")
        return super().answer(method, path, body)


def seen(proxy, version):
    end = time.time() + 20
    while call(proxy.port, "GET", "/seen")[1] != str(version):
        assert time.time() < end, "the proxy never saw it"
        time.sleep(0.01)


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(StagedControl(sys.argv[2]).answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(CheckingProxy(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]).answer)
    mode = (sys.argv[1:] or ["none"])[0]
    with tempfile.TemporaryDirectory() as folder:
        control = start("control", mode)
        fleet = [start("proxy", control.port, os.path.join(folder, f"{n}.json"), n, mode) for n in range(FLEET)]
        for p in fleet:
            seen(p, 1)
        show("change /cart to an empty field", call(control.port, "PUT", "/cart", None))
        for p in fleet[:1] if mode == "stages" else fleet:
            seen(p, 2)                                   # with stages, only proxy 0 gets it now
        for n, p in enumerate(fleet):
            show(f"proxy {n}, {call(p.port, 'GET', '/state')[1]}", call(p.port, "GET", "/cart"))
        if mode == "stages":
            ok = call(fleet[0].port, "GET", "/cart")[0] == 200
            print("GO for the others:", "yes" if ok else "no, the change stops here")
        for p in [control, *fleet]:
            p.kill(); p.wait()
