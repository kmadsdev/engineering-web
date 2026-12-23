import pathlib, shutil, tempfile
from step1 import free, place

RATE = 0.192 / 3600                                 # dollars per second and slot

class Machine:
    def __init__(self, name, size, house):
        self.name, self.size, self.state, self.bill, self.seconds = name, size, "new", 0.0, 0
        self.suitcase = pathlib.Path(house, name + "-disk")         # in another building
        self.cupboard = pathlib.Path(house, name + "-cupboard")     # in this room
        self.suitcase.mkdir()
    def start(self):
        self.host = place(self.size)
        self.cupboard.mkdir()                       # always empty
        self.state, self.seconds = "running", 0
    def wait(self, seconds):                        # a clock that you turn by hand
        if self.state == "running":
            self.seconds += seconds
    def due(self):                                  # by the second, but at least a minute
        return max(self.seconds, 60) * self.size * RATE if self.state == "running" else 0
    def leave(self):                                # what stop and terminate share
        self.bill += self.due()
        free[self.host] += self.size
        shutil.rmtree(self.cupboard)
    def stop(self):
        self.leave()
        self.state = "stopped"
    def terminate(self):
        if self.state == "running":
            self.leave()
        shutil.rmtree(self.suitcase)
        self.state = "terminated"
    def show(self, what):
        files = [f"{d.name.split('-')[1]}: {', '.join(p.name for p in d.iterdir()) or 'empty'}"
                 for d in (self.suitcase, self.cupboard) if d.exists()]
        print(f"{what:<22}{self.state:<12}${self.bill + self.due():.4f}  {' | '.join(files)}")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as house:
        m = Machine("checkout", 1, house)
        m.start()
        (m.suitcase / "orders").write_text("7731")
        (m.cupboard / "today").write_text("41 tickets")
        m.wait(3600); m.show("one hour of work")
        m.stop();     m.show("stop")
        m.wait(3600); m.show("one hour later")
        m.start();    m.show("start")
        m.wait(10);   m.stop(); m.show("stop after 10 s")
        m.terminate(); m.show("terminate")
        assert abs(m.bill - (0.192 + 60 * RATE)) < 1e-12
