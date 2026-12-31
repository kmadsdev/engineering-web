def pack(year, month, day):
    return year << 9 | month << 5 | day        # 4 bits for the month, 5 for the day

def unpack(d):
    return d >> 9, d >> 5 & 0b1111, d & 0b11111

d = pack(2026, 12, 22)
print(d, hex(d), unpack(d))
days = [(2026, 12, 22), (2025, 12, 31), (2026, 1, 31), (2026, 12, 3)]
assert sorted(days) == [unpack(p) for p in sorted(pack(*day) for day in days)]
print("wrong on purpose:", unpack(pack(2026, 12, 33)))
