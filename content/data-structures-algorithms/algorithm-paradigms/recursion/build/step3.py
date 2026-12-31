# How deep can it go? A chain in which each person asks only the next one. python3 step3.py
import sys
from step1 import count

def chain(levels):                      # chain(3) = {"next": {"next": 1}}: three calls deep
    place = 1
    for _ in range(levels - 1):
        place = {"next": place}
    return place

def works(place, answer):
    try:
        return count(place) == answer
    except RecursionError:
        return False

if __name__ == "__main__":
    low, high = 1, 5000                 # low works, high doesn't: halve the distance
    while high - low > 1:
        middle = (low + high) // 2
        low, high = (middle, high) if works(chain(middle), 1) else (low, middle)
    print("limit", sys.getrecursionlimit(), "- deepest chain that works:", low)
    try:
        count(chain(low + 1))
    except RecursionError as error:
        print("one more:", type(error).__name__ + ":", error)
