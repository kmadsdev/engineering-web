import struct

SIZE = 8                                     # bytes per element, the width of a chair
memory = bytearray(4096)                     # the whole building: addresses 0 to 4095

def store(address, value):
    struct.pack_into("<q", memory, address, value)

def load(address):
    return struct.unpack_from("<q", memory, address)[0]

if __name__ == "__main__":
    door = 256
    for seat in range(16):
        store(door + SIZE * seat, 100 + seat)
    print("seat 12 lies at", door, "+ 8 x 12 =", door + SIZE * 12)
    print("its bytes:", memory[352:360].hex(" "), "=", load(352))
    print("seat 16 would be", load(door + SIZE * 16), "and nobody complains")
