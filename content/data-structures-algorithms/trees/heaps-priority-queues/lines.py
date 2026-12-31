# The seven timers as bytes, and which children share a memory line. Run: python3 lines.py
import struct

ENTRY = 16                                                 # 8 bytes of time, 8 bytes of number
def dump():
    array = b"".join(struct.pack("<QQ", time, number) for number, time in enumerate([20, 50, 35, 245, 75, 160, 45], 1))
    for at in range(0, len(array), ENTRY):
        row = array[at:at + ENTRY]
        print(f"{at:04x}  {row[:8].hex(' ')}  {row[8:].hex(' ')}   place {at // ENTRY}: time {struct.unpack('<Q', row[:8])[0]}")

def lines(d, line, shift, families=10_000):
    """Mean number of lines that hold the d children of one place, if the array starts `shift` entries into a line."""
    per = line // ENTRY
    return sum((d * i + d + shift) // per - (d * i + 1 + shift) // per + 1 for i in range(families)) / families

if __name__ == "__main__":
    dump()
    print("\nlines that hold all children of one place")
    print("children   64-byte lines: array at 0   moved     128-byte lines: array at 0   moved")
    for d in (2, 4, 8):
        a, b, c, e = lines(d, 64, 0), lines(d, 64, d - 1), lines(d, 128, 0), lines(d, 128, d - 1)
        print(f"{d:8} {a:26.1f} {b:7.1f} {c:30.1f} {e:7.1f}")
