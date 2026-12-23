"""Break it: a proxy that asks the control program about each request, "just once". Run: python3 step5.py"""
import signal, sys, time
from net import call, serve, start, until
from step2 import Control, Proxy

WAIT = 0.5                                               # seconds the proxy waits for the control program


class AskingProxy(Proxy):
    def answer(self, method, path, body):
        if path != "/version" and call(self.control, "GET", "/may-i", wait=WAIT)[0] != 200:
            return 503, "nobody told me whether I may"
        return super().answer(method, path, body)


def try_ten(port):
    good, begin = 0, time.time()
    for _ in range(10):
        good += call(port, "GET", "/cart", wait=5)[0] == 200
    each = (time.time() - begin) / 10
    return f"{good:>2} of 10 answered, " + (f"about {each:.1f} s each" if each > 0.1 else "under 0.1 s each")


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["table"]:
        serve(Proxy(int(sys.argv[2])).answer)
    if sys.argv[1:2] == ["asks"]:
        serve(AskingProxy(int(sys.argv[2])).answer)
    control = start("control")
    proxies = {"answers from its table": start("table", control.port), "asks each time": start("asks", control.port)}
    for p in proxies.values():
        until(p.port, 1)
    for state in ["healthy", "frozen", "dead"]:
        if state == "frozen":
            control.send_signal(signal.SIGSTOP)          # it takes the call and never answers
        if state == "dead":
            control.kill(); control.wait()
        for name, p in proxies.items():
            print(f"control program {state:<8} proxy {name:<23} {try_ten(p.port)}")
    for p in proxies.values():
        p.kill()
