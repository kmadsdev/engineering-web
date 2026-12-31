# Exercise 1: read an ACK frame. Run: python3 answer1.py
from step1 import packet, read
from step2 import spans
frame = bytes.fromhex("020c0001010205")
_, _, frames = read(packet(bytes(8), 1, frame))
print(spans(frames[0][1]))
assert frames[0][1] == [(11, 12), (2, 7)]
