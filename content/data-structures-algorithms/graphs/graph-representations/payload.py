"""The house as bytes, and the same rows with gaps. Run: python3 payload.py"""
import struct
OFFSETS = [0, 2, 3, 5, 8, 9, 9, 11, 12]
TARGETS = [1, 4, 3, 0, 5, 1, 4, 6, 6, 5, 7, 2]

def show(name, data):
    for at in range(0, len(data), 16):
        print(f"{name:<8} {at:02x}  {data[at:at + 16].hex(' ', 4 if len(data) > 12 else 1)}")

def number(x):                                           # 7 bits per byte, the top bit says "goes on"
    out = bytearray()
    while x > 127:
        out.append(x & 127 | 128)
        x >>= 7
    return bytes(out + bytes([x]))

def gaps(rows):                                          # rows: (vertex, its neighbors in order)
    out = bytearray()
    for u, row in rows:
        for i, v in enumerate(row):
            gap = v - (row[i - 1] if i else u)           # the first one counts from the vertex itself
            out += number(gap - 1 if i else 2 * gap if gap >= 0 else -2 * gap - 1)
    return bytes(out)

if __name__ == "__main__":
    show("offsets", struct.pack("<9i", *OFFSETS))
    show("targets", struct.pack("<12i", *TARGETS))
    house = [(u, TARGETS[OFFSETS[u]:OFFSETS[u + 1]]) for u in range(8)]
    show("gaps", gaps(house))
    assert len(gaps(house)) == 12                        # here every gap fits into one byte
    print("a row of a large graph, 700000 -> 700003 700010 912345:", gaps([(700_000, [700_003, 700_010, 912_345])]).hex(" "))
