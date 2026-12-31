# Step 4: three real processes, real files, and a real kill. Everything talks through sockets in a
# temporary folder. Run: python3 step4.py            (C dies with all votes, before its line)
#                    or: python3 step4.py late       (C dies after its line, before it tells anybody)
import atexit, json, os, signal, socket, subprocess, sys, tempfile, time

def call(home, who, limit=2.0, **message):         # one question, one answer, or None
    try:
        with socket.socket(socket.AF_UNIX) as s:
            s.settimeout(limit)
            s.connect(f"{home}/{who}.sock")
            s.sendall(json.dumps(message).encode() + b"\n")
            return json.loads(s.makefile().readline())
    except (OSError, ValueError):
        return None                                # dead, silent or too late: from here they look the same

def write(path, entry):                            # first the disk, then the mouth
    with open(path, "a") as f:
        f.write(json.dumps(entry) + "\n")
        f.flush()
        os.fsync(f.fileno())

def read(path):
    return [json.loads(line) for line in open(path)] if os.path.exists(path) else []

def serve(home, who, answer, tick=lambda: None):   # one message after the other
    path = f"{home}/{who}.sock"
    if os.path.exists(path):
        os.remove(path)
    with socket.socket(socket.AF_UNIX) as s:
        s.bind(path)
        s.listen(50)
        s.settimeout(0.05)
        while os.getppid() == PARENT:              # ends with the program that started it
            tick()
            try:
                caller, _ = s.accept()
            except socket.timeout:
                continue
            with caller:
                try:
                    caller.settimeout(1)
                    reply = answer(json.loads(caller.makefile().readline()))
                    caller.sendall(json.dumps(reply).encode() + b"\n")
                except (OSError, ValueError, KeyError, TypeError, AttributeError):
                    pass                           # the caller is gone, or that wasn't a message

def shard(home, who, row, balance):
    log, rows, ready, over = f"{home}/{who}.log", {row: balance}, {}, set()
    for e in read(log):                            # after a crash: read the disk from the top
        if e["what"] == "prepared":
            ready[e["tx"]] = e
        else:
            e = {**ready.pop(e["tx"]), "what": e["what"]}
            over.add(e["tx"])
            rows[e["row"]] += e["change"] if e["what"] == "commit" else 0

    def finish(tx, word):
        if word in ("commit", "abort"):
            over.add(tx)
        if tx in ready and word in ("commit", "abort"):
            write(log, {"what": word, "tx": tx})
            e = ready.pop(tx)
            rows[e["row"]] += e["change"] if word == "commit" else 0
        return "done"

    def answer(m):
        locked = any(e["row"] == m.get("row") for e in ready.values())
        if m["do"] == "prepare":
            if m["tx"] in ready:                   # the same question again, or a second, different one
                e = ready[m["tx"]]
                return "yes" if (e["row"], e["change"]) == (m["row"], m["change"]) else "no"
            if m["tx"] in over:
                return "no"
            if locked or rows.get(m["row"], -1) + m["change"] < 0 or m["row"] not in rows:
                return "no"
            write(log, {"what": "prepared", "tx": m["tx"], "row": m["row"], "change": m["change"]})
            ready[m["tx"]] = m
            return "yes"
        if m["do"] == "finish":
            return finish(m["tx"], m["word"])
        if m["do"] == "pay":                       # an ordinary payment on this shard alone
            return "locked" if locked else "paid" if m["row"] in rows else "no such row"
        return {"rows": rows, "stuck": sorted(ready)}

    asked = [0.0]
    def tick():                                    # whoever has promised and hears nothing, asks
        if ready and time.monotonic() - asked[0] > 0.1:
            asked[0] = time.monotonic()
            for tx in list(ready):
                finish(tx, call(home, "C", 0.2, do="ask", tx=tx))
    serve(home, who, answer, tick)

def coordinator(home, die):
    register = f"{home}/C.register"
    committed = {e["tx"] for e in read(register)}

    def answer(m):
        if m["do"] == "ask":                       # one message at a time, so nobody is counting votes now
            return "commit" if m["tx"] in committed else "abort"
        if m["tx"] in committed:
            return "commit"                        # sent twice, done once
        work = m["work"]
        votes = [call(home, s, do="prepare", tx=m["tx"], row=r, change=c) for s, r, c in work]
        if die == "early":
            os.kill(os.getpid(), signal.SIGKILL)   # all votes are here, the line isn't written
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            write(register, {"tx": m["tx"]})
            committed.add(m["tx"])
        if die == "late":
            os.kill(os.getpid(), signal.SIGKILL)   # the line is written, nobody knows
        for s, _, _ in work:
            call(home, s, do="finish", tx=m["tx"], word=word)
        return word
    serve(home, "C", answer)

class Cluster:                                     # starts the three, and ends them
    def __init__(self):
        self.home, self.kids = tempfile.mkdtemp(prefix="2pc-"), {}
        atexit.register(self.stop)
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))

    def start(self, who, *more):
        self.kids[who] = subprocess.Popen([sys.executable, os.path.abspath(__file__), "child", str(os.getpid()), self.home, who, *more])
        while call(self.home, who, do="ask" if who == "C" else "look", tx="-") is None:
            time.sleep(0.01)

    def stop(self):
        for kid in self.kids.values():
            kid.kill()
            kid.wait()
        subprocess.run(["rm", "-r", self.home])

    def look(self):
        a, b = (call(self.home, s, do="look") for s in ("shard3", "shard7"))
        return f"Ana {a['rows']['Ana']}  Bruno {b['rows']['Bruno']}  stuck: {a['stuck'] + b['stuck'] or 'nobody'}"

    def settled(self):                             # wait for the state, not for a time
        while any(call(self.home, s, do="look")["stuck"] for s in ("shard3", "shard7")):
            time.sleep(0.02)

if __name__ == "__main__" and sys.argv[1:2] == ["child"]:
    PARENT, home, who = int(sys.argv[2]), sys.argv[3], sys.argv[4]
    coordinator(home, sys.argv[5]) if who == "C" else shard(home, who, sys.argv[5], int(sys.argv[6]))
elif __name__ == "__main__":
    die = "late" if sys.argv[1:] == ["late"] else "early"
    t1 = dict(do="transfer", tx="T1", work=[["shard3", "Ana", -100], ["shard7", "Bruno", 100]])
    k = Cluster()
    k.start("shard3", "Ana", "500")
    k.start("shard7", "Bruno", "50")
    k.start("C", die)
    print("before:              ", k.look())
    print("C's answer to T1:    ", call(k.home, "C", **t1))
    print("C is dead:           ", k.look())
    print("Ana pays for coffee: ", call(k.home, "shard3", do="pay", row="Ana"))
    k.kids["shard3"].kill()
    k.kids["shard3"].wait()
    k.start("shard3", "Ana", "500")
    print("shard 3 restarted:   ", k.look())
    k.start("C", "never")
    k.settled()
    print("C is back:           ", k.look())
    print("Ana pays for coffee: ", call(k.home, "shard3", do="pay", row="Ana"))
    print("T1 is sent once more:", call(k.home, "C", **t1), "", k.look())
    print("C's register:        ", read(f"{k.home}/C.register") or "empty")
