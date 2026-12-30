# Step 1: one line of the card as bytes, and back. Run: python3 step1.py
def put_varint(n):
    out = bytearray()
    while n > 127:
        out.append(n & 127 | 128)       # seven bits, and the top bit says: more follows
        n >>= 7
    out.append(n)                       # the last group, its top bit is 0
    return bytes(out)

def get_varint(data, pos):
    value = shift = 0
    while True:
        byte = data[pos]
        pos += 1
        value |= (byte & 127) << shift  # the first byte holds the lowest seven bits
        shift += 7
        if byte < 128:
            return value, pos

if __name__ == "__main__":
    line = put_varint(4 << 3 | 0) + put_varint(12990)
    print("write line 4, 12990:", line.hex(" "))
    tag, pos = get_varint(line, 0)
    value, pos = get_varint(line, pos)
    print("read:                field", tag >> 3, "wire type", tag & 7, "value", value)
