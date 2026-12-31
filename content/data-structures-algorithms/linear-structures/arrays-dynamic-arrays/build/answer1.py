RECORD, LINE = 24, 64
for i in range(9):
    first, last = RECORD * i, RECORD * i + RECORD - 1
    lines = last // LINE - first // LINE + 1
    print(f"record {i}: bytes {first:3} to {last:3}, {lines} line{'s' if lines > 1 else ''}")
cut = sum(RECORD * i // LINE != (RECORD * i + RECORD - 1) // LINE for i in range(1000000))
print(f"{cut / 1000000:.0%} of a million records lie across a border")
