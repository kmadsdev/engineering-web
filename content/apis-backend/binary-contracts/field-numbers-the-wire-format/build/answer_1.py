# Exercise 1: 300 by hand, and the same by program. Run: python3 answer_1.py
from step1 import get_varint, put_varint

n = 300
low, high = n % 128, n // 128
print(f"300 = {high} x 128 + {low}, so the bytes are {low + 128:02x} {high:02x}")
assert put_varint(300) == bytes([low + 128, high])
data = bytes.fromhex("28 ac 02")
tag, pos = get_varint(data, 0)
print("28 ac 02 = field", tag >> 3, "value", get_varint(data, pos)[0])
