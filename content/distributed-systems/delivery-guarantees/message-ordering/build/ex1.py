# Exercise 1: lanes for the biggest sale, and the chance of overtaking behind a backlog.
import math
rate, work = 463, 0.020                                # events per second, seconds per event
print("one lane does", round(1 / work), "events/s")
print("lanes that are never full on average:", math.ceil(rate * work))
print(f"load of 12 lanes: {rate * work / 12:.0%}")
overtaken = lambda n, d: ((n - 1) / n) ** d / 2
print(f"16 workers, 10 places apart: {overtaken(16, 10):.1%}")
