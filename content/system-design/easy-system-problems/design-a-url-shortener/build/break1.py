# Break it, 1: the name is the beginning of a hash, and nobody looks whether it's taken. Run: python3 break1.py
import hashlib
from step1 import base62

def cut_hash(url, length):
    return base62(int.from_bytes(hashlib.sha256(url.encode()).digest()[:8], "big") % 62 ** length, length)

for length in (3, 4, 5):
    book, i = {}, 0
    while (name := cut_hash(f"https://example.com/{i}", length)) not in book:
        book[name], i = i, i + 1
    print(f"{length} characters: /{book[name]} and /{i} are both {name}, after {i + 1:,} of {62 ** length:,} names ({(i + 1) / 62 ** length:.3%})")
