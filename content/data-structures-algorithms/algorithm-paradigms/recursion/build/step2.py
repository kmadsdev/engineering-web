# The same count, and after each event the slips of everybody who waits. python3 step2.py
from step1 import ZOO

slips = []                              # a copy for our eyes: Python keeps the real ones itself
calls = most = 0

def count(place, name):
    global calls, most
    slips.append([name, 0])             # [who is asked, sum so far]
    calls += 1
    most = max(most, len(slips))
    show("asks" if isinstance(place, dict) else "counts")
    if isinstance(place, int):
        slips[-1][1] = place
    else:
        for part, inner in place.items():
            answer = count(inner, part)
            slips[-1][1] += answer
    answer = slips[-1][1]
    show(f"answers {answer}")
    slips.pop()                         # the slip goes into the bin
    return answer

def show(what):
    print(f"{slips[-1][0]:<9} {what:<11}", " > ".join(f"{name} {total}" for name, total in slips))

if __name__ == "__main__":
    print("who       does        slips on the desks, with the sum so far")
    count(ZOO, "zoo")
    print(calls, "calls, at most", most, "slips at once")
    assert (calls, most) == (7, 3)
