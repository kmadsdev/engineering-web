# Plays a shop that calls server.py and loses answers. Run: python3 play.py [1 2 3 4 5 6]
import http.client, json, os, random, socket, sqlite3, subprocess, sys, tempfile, threading, time

HERE, PORT = os.path.dirname(os.path.abspath(__file__)), None      # each server gets a free port
KEY, BODY = "mia-1", {"order": "ord_7Q2M9KX4", "amount": 12990}


class Server:
    def __init__(self, version, **env):
        self.version, self.folder = version, tempfile.mkdtemp()
        self.env = {**os.environ, **env}
        self.start()

    def start(self):
        global PORT
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); PORT = s.getsockname()[1]
        self.process = subprocess.Popen([sys.executable, f"{HERE}/server.py", str(self.version), str(PORT), self.folder], env=self.env)
        while True:                                    # wait until it opens its door
            if self.process.poll() is not None: sys.exit("server.py stopped at once, its message is above")
            try: return socket.create_connection(("127.0.0.1", PORT), 1).close()
            except OSError: time.sleep(0.02)

    def transfers(self):
        return sqlite3.connect(f"{self.folder}/bank.db").execute("SELECT count(*) FROM transfer").fetchone()[0]

    def stop(self, note):
        print(f"   => the bank moved the money {self.transfers()} time(s). {note}")
        self.process.kill(); self.process.wait()


def call(key=KEY, body=BODY, patience=5, crash=None):
    door = http.client.HTTPConnection("127.0.0.1", PORT, timeout=patience)
    try:
        door.request("POST", "/v1/payments", json.dumps(body), {"Idempotency-Key": key, **({"X-Crash": crash} if crash else {})})
        answer = door.getresponse()
        return f"{answer.status} {answer.read().decode()}"
    except (OSError, http.client.HTTPException):
        return "no answer"
    finally:
        door.close()


def show(what, result): print(f"   {what:<34} {result}")


def lost_then_again(version, note):
    s = Server(version)
    show("call, line dead after 0.1 s", call(patience=0.1)); time.sleep(0.3)
    show("same call again", call())
    s.stop(note)


def two_at_once(version, note):
    s, results = Server(version), []
    pair = [threading.Thread(target=lambda: results.append(call())) for _ in "ab"]
    for t in pair: t.start()
    for t in pair: t.join()
    for r in sorted(results): show("one of two calls at once", r)
    show("same call later", call())
    s.stop(note)


def killed(version, point, note, **env):
    s = Server(version, **env)
    show(f"call, server killed {point}", call(crash=point))
    s.process.wait(); s.start()
    show("same call at once", call()); time.sleep(0.7)
    show("same call 0.7 s later", call())
    s.stop(note)


def many(version, shares, n=100):                      # every payment is repeated until an answer arrives
    s, extra = Server(version, BANK_TIME="0"), []
    for share in shares:
        before, dice = s.transfers(), random.Random(f"{version} {share}")
        for i in range(n):
            while call(key=f"{share}-order-{i}")[:3] != "201" or dice.random() < share: pass
        extra.append(s.transfers() - before - n)
    s.process.kill(); s.process.wait()
    return extra


def measure():
    print("   answers lost   extra, version 1   extra, version 4   formula 100 x b / (1 - b)")
    shares = (0, 0.1, 0.2, 0.3, 0.4)
    for b, v1, v4 in zip(shares, many(1, shares), many(4, shares)):
        print(f"   {b:>11.0%} {v1:>18} {v4:>18} {100 * b / (1 - b):>20.0f}")


STEPS = {
    "1": ("Version 1, no key", lambda: lost_then_again(1, "One cake, paid twice.")),
    "2": ("Version 2, look in the book first", lambda: (lost_then_again(2, "Repaired."), two_at_once(2, "Both looked before either had written."))),
    "3": ("Version 3, write first", lambda: (two_at_once(3, "The index let one through."), killed(3, "after bank", "Right, but the shop never hears it."))),
    "4": ("Version 4, take over after 0.6 s", lambda: [killed(4, p, "Right, and the shop knows.") for p in ("before bank", "after bank")]),
    "5": ("Break it: a bank without a memory", lambda: killed(4, "after bank", "Our book is perfect, and wrong.", BANK_REMEMBERS="no")),
    "6": ("Measure it: 100 payments, repeated until answered", measure)}

if __name__ == "__main__":
    for step in sys.argv[1:] or STEPS:
        print(f"Step {step}. {STEPS[step][0]}"); STEPS[step][1]()
