# Exercise 2: how many places does a burst need, and how long until the queue is empty again?
def places(rate_in, rate_out, seconds):
    return max(0, (rate_in - rate_out) * seconds)

def drain(waiting, rate_in, rate_out):
    if rate_in >= rate_out:
        raise ValueError("it never drains: as much comes in as goes out")
    return waiting / (rate_out - rate_in)

need = places(90, 50, 1.5)
print(f"a burst of 90/s for 1.5 s needs {need:.0f} places")
print(f"and with 40/s afterwards it's gone in {drain(need, 40, 50):.0f} s")
try:
    drain(need, 50, 50)
except ValueError as error:
    print("with 50/s afterwards:", error)
