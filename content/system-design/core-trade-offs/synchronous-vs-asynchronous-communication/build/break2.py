# Break it, 2: work "on the side" that isn't. Each login leaves a note for a statistics service that is down.
import queue, sys, threading, time

notes, dropped = queue.Queue(maxsize=3), 0                         # room for three notes, and nobody takes them away

def login(name, careful):
    global dropped
    if not careful: notes.put(name)                                # full? put() waits. The word "queue" doesn't help
    else:
        try: notes.put_nowait(name)
        except queue.Full: dropped += 1                            # a lost note is counted, the login goes on
    print(f"  {name} is in", flush=True)

for careful in False, True:
    notes, dropped = queue.Queue(maxsize=3), 0
    print("put_nowait() and a counter:" if careful else "put():")
    people = [threading.Thread(target=login, args=(f"visitor {n}", careful), daemon=True) for n in range(1, 6)]
    for p in people: p.start(); time.sleep(0.01)
    time.sleep(0.5)
    print(f"  after half a second {sum(p.is_alive() for p in people)} of 5 still wait, {dropped} notes dropped")
