# Step 4: whatever takes long goes to Dr. Leopold and his two assistants.
# Run: python3 step4.py
import socket, time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from step1 import Tablet
from step3 import READ, Ward, heart, reading, start

class WardWithDoctors(Ward):
    WAITING = 20                                         # strips on the doctors' table, then "busy"
    def __init__(self, job=heart):
        super().__init__()
        self.job, self.doctors = job, ThreadPoolExecutor(3)
        self.finished, self.jobs = deque(), 0
        self.lamp, self.switch = socket.socketpair()     # the doctors' own lamp on the panel
        self.lamp.setblocking(False); self.switch.setblocking(False)
        self.panel.register(self.lamp, READ, self)

    def handle(self, room, line):
        if line != "heart": return super().handle(room, line)
        if self.jobs >= self.WAITING:
            room.outbox += b"busy, try again\n"; return self.speak(room, go_on=False)
        self.jobs += 1; room.busy = True
        self.panel.unregister(room.sock)                 # its next lines wait, so the order stays
        self.doctors.submit(self.job).add_done_callback(lambda job: self.done(room, job))

    def done(self, room, job):                           # runs in a doctor's thread
        self.finished.append((room, job))                # hand over the result, touch nothing else
        try: self.switch.send(b"!")
        except BlockingIOError: pass                     # the lamp is on already

    def listen(self, room):
        if room is not self: return super().listen(room)
        self.lamp.recv(4096)                             # first the lamp off, then empty the table
        while self.finished:
            room, job = self.finished.popleft(); self.jobs -= 1; room.busy = False
            self.panel.register(room.sock, READ, room)
            room.outbox += b"heart: failed\n" if job.exception() else job.result().encode()
            self.speak(room)

def demo(ward):
    start(ward); rooms = [Tablet(ward.port) for _ in range(50)]
    for r in rooms: r.send("light\n")
    assert all(r.line() == "noted: light" for r in rooms)
    reading.clear(); rooms[12].send("heart\nwater\n"); reading.wait()
    t = time.perf_counter(); rooms[23].send("water\n"); rooms[23].line()
    waited = (time.perf_counter() - t) * 1000
    rooms[31].send("heart\n" + "x" * 200)                 # a stranger: a job, and behind it a line without an end
    assert rooms[31].line().startswith("heart") and rooms[31].line() is None     # served, then sent away
    rooms[23].send("light\n"); assert rooms[23].line() == "noted: light"         # and the ward lives on
    return waited, rooms[12].line(), rooms[12].line()

if __name__ == "__main__":
    for name, ward in ("nurse reads the strip", Ward()), ("a doctor reads it", WardWithDoctors()):
        waited, first, second = demo(ward)
        print(f"{name:22} room 23 waits {'more than 20 ms' if waited > 20 else 'less than 20 ms'}"
              f" | room 12: {first}, {second}")
