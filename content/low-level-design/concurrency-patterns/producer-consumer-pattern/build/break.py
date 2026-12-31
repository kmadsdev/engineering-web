# Break it: the only child leaves the table with an error. What does the cook notice, and when?
import sys, time
from threading import Thread
from step3 import Closed, ClosingPlate

class Late(Exception):
    pass

class PatientPlate(ClosingPlate):
    def put_within(self, item, seconds):
        end = time.monotonic() + seconds
        with self.lock:
            while len(self.row) == self.room and not self.closed:
                if not self.space.wait(max(0, end - time.monotonic())) and time.monotonic() >= end:
                    raise Late(f"no room for {item} within {seconds} s")
        self.put(item)                          # one cook only: nobody else can take the place

plate, told, learned = PatientPlate(5, "wait"), [], []

def child(says_goodbye, picky=True, pause=0):
    try:
        for pancake in plate:
            if picky and pancake == 3:
                raise ValueError("number 3 has a hair in it")
            time.sleep(pause)
    except ValueError as error:
        told.append(str(error))                 # a thread's error ends the thread, not the program
    finally:
        if says_goodbye:
            plate.close()

def cook(put):
    try:
        for n in range(1, 21):
            put(n)
        learned.append("all 20 placed")
    except (Closed, Late) as error:
        learned.append(str(error))

def dying(how):
    eater = Thread(target=child, args=(how == "goodbye",))
    baker = Thread(target=cook, daemon=True, args=(
        (lambda n: plate.put_within(n, 0.5)) if how == "deadline" else plate.put,))
    eater.start(); baker.start(); eater.join(); baker.join(2)
    print("the child:", told[0])
    print(f"Magnus learns it: {learned[0]}" if learned else
          f"after 2 s Magnus still waits: {len(plate.row)} on the plate, no error, no work")

def healthy():
    """A child that needs 0.03 s for each pancake and never leaves, with two limits."""
    global plate
    for limit in (0.5, 0.003):
        plate = PatientPlate(5, "wait")
        learned.clear()
        eater = Thread(target=child, args=(False, False, 0.03))
        eater.start()
        cook(lambda n: plate.put_within(n, limit))
        plate.close()
        eater.join()
        print(f"limit {limit} s: " + ("all 20 placed" if learned[0].startswith("all") else "Magnus gives up, and the child is sitting there"))

if __name__ == "__main__":
    if sys.argv[1:] not in (["silent"], ["goodbye"], ["deadline"], ["healthy"]):
        raise SystemExit("python3 break.py silent | goodbye | deadline | healthy")
    healthy() if sys.argv[1] == "healthy" else dying(sys.argv[1])
