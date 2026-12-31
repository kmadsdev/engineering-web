# Step 4: a router. New Ethernet header, TTL minus 1, checksum patched, nothing else.
# Run: python3 step4.py, or python3 step4.py bit
from step3 import *


def router(frame, target, source):
    packet = frame[14:-4]
    old, check = struct.unpack("!HH", packet[8:12])        # TTL and protocol, checksum
    if old >> 8 <= 1:
        raise SystemExit("TTL is used up, packet thrown away")
    new = old - 0x0100
    patched = ones_sum(struct.pack("!HHH", check ^ 0xFFFF, old ^ 0xFFFF, new)) ^ 0xFFFF
    packet = put(put(packet, 8, new), 10, patched)
    assert packet == fill(packet)                          # as if computed from scratch
    return crc(ethernet(packet, target, source))


def travel(frame, routers=14):
    for n in range(1, routers + 1):                        # the MACs of the toy count up: 21 to 22, 23 to 24 ...
        frame = router(frame, f"00005e0053{0x20 + 2 * n:02x}", f"00005e0053{0x1F + 2 * n:02x}")
        yield n, frame


if __name__ == "__main__":
    print("behind       to            from          TTL  IP check  TCP check  CRC")
    for n, frame in [(0, FRAME)] + list(travel(FRAME)):
        if n in (0, 1, 2, 14):
            print(f"router {n:2}    {frame[:6].hex()}  {frame[6:12].hex()}  {frame[22]:3}  {frame[24:26].hex()}"
                  f"      {frame[50:52].hex()}       {frame[-4:].hex()}")
    if "bit" in sys.argv:
        print("a bit flips in the memory of router 3, before it computes the new CRC:")
        *_, (_, third) = travel(FRAME, 3)
        broken = crc(flip(third, 70)[:-4])
        print(", ".join(unwrap(broken)[0]))
