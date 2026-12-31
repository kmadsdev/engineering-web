# A test in which the bad order comes every time. Run: python3 step2.py
import threading
from step1 import Bank, teller

LIMIT = 1.0                                  # seconds until a teller stops waiting for the other one

def stays_on_the_line(line):
    def cured(bank, me, pause):
        with line: teller(bank, me, pause)   # look and act under one lock
    return cured

def test(teller, rounds):
    both_paid = opened = 0
    for _ in range(rounds):
        bank, gate, met = Bank(), threading.Barrier(2), []
        def pause():                         # nobody goes on before both have looked
            try: gate.wait(LIMIT); met.append(1)
            except threading.BrokenBarrierError: pass
        crew = [threading.Thread(target=teller, args=(bank, me, pause)) for me in (0, 1)]
        for t in crew: t.start()
        for t in crew: t.join()
        both_paid += sum(bank.till) > 80
        opened += len(met) == 2
    return both_paid, opened

if __name__ == "__main__":
    print("without a lock: both paid in %d of 1000 rounds, both stood at the barrier in %d" % test(teller, 1000))
    print("with a lock:    both paid in %d of 3 rounds, both stood at the barrier in %d" % test(stays_on_the_line(threading.Lock()), 3))
