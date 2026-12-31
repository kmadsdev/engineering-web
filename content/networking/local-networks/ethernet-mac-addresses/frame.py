# The question "who has 10.20.0.20?" as a frame, byte by byte. Run: python3 frame.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import build, mac, EVERYBODY

LAPTOP = "00:00:5e:00:53:10"
ip = lambda text: bytes(int(p) for p in text.split("."))
question = bytes.fromhex("0001 0800 06 04 0001") + mac(LAPTOP) + ip("10.20.0.10") + bytes(6) + ip("10.20.0.20")
frame = build(EVERYBODY, LAPTOP, 0x0806, question)
FIELDS = (("destination: everybody", 6), ("source: the laptop", 6), ("type: ARP", 2), ("data: the question", 28), ("filling", 18), ("check value", 4))

def wire(byte):
    return "".join(str(byte >> i & 1) for i in range(8))

if __name__ == "__main__":
    assert len(question) == 28 and len(frame) == 64
    at = 0
    for name, size in FIELDS:
        print(f"{at:3}  {name:23} {size:3}  {frame[at:at + size].hex(' ')}")
        at += size
    print(f"{at} bytes, and 8 before and 12 after them on the wire: {(at + 20) * 8} ns at 1 Gbit/s")
    for text in ("00", "ff", "01", "02", "da"):
        b = int(text, 16)
        print(f"first byte {text}: written {b:08b}, on the wire {wire(b)}  {'group' if b & 1 else 'one machine':11}  {'set locally' if b & 2 else 'from the factory'}")
