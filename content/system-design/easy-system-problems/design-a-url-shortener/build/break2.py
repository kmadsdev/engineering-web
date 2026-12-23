# Break it, 2: a rival buys three links in a row and undoes a weak shuffle. Run: python3 break2.py
from step1 import base62, number
from step5 import shuffle

SIZE = 2 ** 41                               # a power of two below 62**7
SECRET_FACTOR = 1_234_567_890_123            # odd, so that every number gets its own name
weak = lambda n: n * SECRET_FACTOR % SIZE

def attack(make, first):                     # sees only names
    a, b, c = (number(base62(make(first + i), 7)) for i in range(3))
    factor = (b - a) % SIZE                  # each step adds the factor once
    if (c - b) % SIZE != factor or factor % 2 == 0:
        return "no pattern"
    return f"the counter stands at {a * pow(factor, -1, SIZE) % SIZE:,}"

print("multiplied:", attack(weak, 18_260_734_648))
print("Feistel:   ", attack(shuffle, 18_260_734_648))
