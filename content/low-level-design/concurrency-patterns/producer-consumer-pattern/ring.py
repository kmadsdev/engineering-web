# The ring of 30 places as it lies in memory: two running counts, then 30 numbers of 4 bytes. Run: python3 ring.py
import struct

ROOM = 30
ring = bytearray(8 + 4 * ROOM)

def put(frame):
    written, taken = struct.unpack_from("<II", ring, 0)
    assert written - taken < ROOM, "full"
    struct.pack_into("<I", ring, 8 + 4 * (written % ROOM), frame)
    struct.pack_into("<I", ring, 0, written + 1)

def take():
    written, taken = struct.unpack_from("<II", ring, 0)
    assert written > taken, "empty"
    struct.pack_into("<I", ring, 4, taken + 1)
    return struct.unpack_from("<I", ring, 8 + 4 * (taken % ROOM))[0]

def show(title):
    written, taken = struct.unpack_from("<II", ring, 0)
    print(f"{title}: written {written}, taken {taken}, waiting {written - taken}, "
          f"next write at place {written % ROOM}, next read at place {taken % ROOM}")
    for at in (0, 16, 112):
        print(f"  {at:02x}  {ring[at:at + 16].hex(' ')}")

taken = 0
for frame in range(1, 181):                     # the times of frames.py: the encoder takes one every 20 ms
    now = (frame - 1) * 10
    while taken < frame - 1 and taken * 12 <= now:
        taken += 1
        assert take() == taken
    if frame == 180:
        show("before frame 180")
    put(frame)
show("after frame 180 ")
