# The four words that Qualys saw in its debugger, made again with the insertion phase of glibc 2.37.
# Memory in front of the array is a list, so nothing real is overwritten. Run: python3 case.py
INT_MIN = -2**31
wrap = lambda x: (x + 2**31) % 2**32 - 2**31
compare = lambda a, b: wrap(a - b)          # return a - b, in 32 bits
canary = wrap(0xc6109e4c)
memory = [0x00528002, 0, canary] + [0, 0, 0, 0, 0, INT_MIN, 0, 0]
base = 3                                    # here the array begins
before = list(memory)

small = base                                # the smallest of the first five goes to the front
for run in range(base + 1, base + 5):
    if compare(memory[run], memory[small]) < 0:
        small = run
memory[base], memory[small] = memory[small], memory[base]
for run in range(base + 2, len(memory)):    # the rest walks left, and nobody looks for the start
    place = run - 1
    while compare(memory[run], memory[place]) < 0:
        place -= 1
    memory.insert(place + 1, memory.pop(run))

print("word                before       after")
for i, name in enumerate(["address ...f008", "address ...f00c", "canary  ...f010", "array[0] ..f014"]):
    print(f"{name}  {before[i] % 2**32:#010x}  {memory[i] % 2**32:#010x}")
assert [w % 2**32 for w in memory[:4]] == [0x00528002, 0x80000000, 0, 0xc6109e4c]
