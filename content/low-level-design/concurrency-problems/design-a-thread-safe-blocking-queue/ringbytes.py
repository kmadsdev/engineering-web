"""The ring as a C program would store it: 16 slots of 8 bytes, then head, tail and count. Slot 5 before and after.
Run: python3 ringbytes.py"""
import ctypes

class Item(ctypes.LittleEndianStructure):
    _fields_ = [("cook", ctypes.c_uint32), ("number", ctypes.c_uint32)]
class Ring(ctypes.LittleEndianStructure):
    _fields_ = [("slots", Item * 16), ("head", ctypes.c_uint32), ("tail", ctypes.c_uint32), ("count", ctypes.c_uint32), ("closed", ctypes.c_uint32)]

ring = Ring()
def put(cook, number):
    assert ring.count < 16
    ring.slots[ring.tail] = Item(cook, number); ring.tail = (ring.tail + 1) % 16; ring.count += 1
def take():
    assert ring.count > 0
    item = ring.slots[ring.head]; answer = (item.cook, item.number)
    ring.slots[ring.head] = Item(0, 0); ring.head = (ring.head + 1) % 16; ring.count -= 1
    return answer
def show(title, first=0, end=144):
    raw = bytes(ring)
    if title: print(title)
    for at in range(first, end, 16): print(f"  {at:3}  {raw[at:at + 8].hex(' ')}   {raw[at + 8:at + 16].hex(' ')}")

for number in range(21):
    if number >= 16: take()
    put(number % 4 + 1, number)
assert ctypes.sizeof(ring) == 144 and (ring.head, ring.tail, ring.count) == (5, 5, 16)
show("full: head 5, tail 5, count 16")
assert take() == (2, 5)
show("guest 1 has taken item 5", 32, 48); show("", 128)
put(3, 21)
assert (ring.head, ring.tail, ring.count, ring.slots[5].number) == (6, 6, 16, 21)
show("cook 3 has put item 21 there", 32, 48); show("", 128)
