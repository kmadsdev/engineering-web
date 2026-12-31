"""Eight records of 16 bytes before, during and after a merge. Run: python3 bytes.py"""
import calendar, struct

def record(day, number):
    return struct.pack("<qq", calendar.timegm((1975, 6, day, 12, 0, 0)), number)      # noon, UTC

def day(at):
    return (struct.unpack_from("<q", data, at)[0] - calendar.timegm((1975, 6, 1, 0, 0, 0))) // 86400 + 1

def show(title):
    days.append([title] + [day(at) for at in range(0, 128, 16)])

days = []
data = bytearray(b"".join(record(d, n) for d, n in ((1, 11), (2, 12), (5, 13), (9, 14), (3, 21), (5, 22), (6, 23), (8, 24))))
print("place  seconds since 1970, 8 bytes  number, 8 bytes")
for at in range(0, 128, 16):
    print(f"  {at:02x}   {data[at:at + 8].hex(' ')}      {data[at + 8:at + 16].hex(' ')}   June {day(at)}, photo {data[at + 8]}")
show("before")
table = bytes(data[:64])                    # the left pile goes to the second table
left, right, to = 0, 64, 0
while left < 64:
    if right == 128 or table[left:left + 8][::-1] <= data[right:right + 8][::-1]:      # the highest byte comes last
        data[to:to + 16] = table[left:left + 16]
        left += 16
    else:
        data[to:to + 16] = data[right:right + 16]
        right += 16
    to += 16
    show(f"after {to // 16}")
print("\nplace      " + "".join(f"{at:4x}" for at in range(0, 128, 16)))
for title, *row in days:
    print(f"{title:9}  " + "".join(f"{d:4}" for d in row))
print("photos     " + "".join(f"{data[at + 8]:4}" for at in range(0, 128, 16)))
