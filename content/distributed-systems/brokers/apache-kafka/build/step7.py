# Step 7: Jarle's station burns down (kill -9). The island goes on with its copy.
import atexit, os, signal, subprocess, sys, tempfile, threading
from step1 import sheet
from step3 import Line
from step5 import Patient, Reader
from step6 import Copy, Leader

if sys.argv[1:2] == ["station"]:                                          # the leader is a program of its own
    signal.signal(signal.SIGTERM, lambda *_: os._exit(0))
    print(Leader(sys.argv[2]).port, flush=True)
    sys.stdin.read()                                                      # ends when the parent is gone
    os._exit(0)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
        child = subprocess.Popen([sys.executable, __file__, "station", a], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        atexit.register(child.kill)
        port = int(child.stdout.readline())
        island, lighthouse = Copy(port, b"island", b), Copy(port, b"lighthouse", c)
        post, thanked = Line(port), 0
        for n in range(12):
            post.ask(b"P", 17, wait=20000, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
            thanked += 16
        island.stop(), lighthouse.stop()                                  # the line to the coast is cut first
        try:
            post.ask(b"P", 17, wait=300, raw=sheet(["the eagle"]))
        except ValueError:
            print("the eagle got no thank-you")
        child.send_signal(signal.SIGKILL)
        child.wait()
        with open(os.path.join(a, "17"), "ab") as torn:
            torn.write(sheet(["a stork"])[:20])                           # what a crash in the middle of a write leaves behind
        print(f"Jarle's station is gone. Thanked for {thanked} birds, the island has {island.folder.next}")
        new = Patient(b)
        first, _ = Line(new.port).ask(b"P", 17, raw=sheet(["a crane"]))
        print("the island goes on. The crane gets the number", first)
        kerstin = Reader(new.port, "Kerstin")
        kerstin.fetch()
        print("Kerstin reads", len(kerstin.seen), "birds. The last:", kerstin.seen[-1])
        assert [b for _, b in kerstin.seen[:thanked]] == [f"gull {i}" for i in range(thanked)]
        old = Patient(a).folders[17]
        print("Jarle's folder, opened again: next number", old.next, "- half a sheet was cut off, and his bird 192 is an eagle")
