# The word of a lock from Fly.io's case, cleared once and cleared twice. Run: python3 lockword.py
WRITER_PARKED, WRITER = 0b0010, 0b1000
ALL = (1 << 64) - 1

def clear(word):                             # "add the negative of the two bits": right only if both are set
    return (word - (WRITER | WRITER_PARKED)) & ALL

for name, word in (("both bits set", WRITER | WRITER_PARKED), ("one already cleared", WRITER)):
    after = clear(word)
    print(f"{name:20} {word:04b}  ->  {after:#018x}   readers counted: {after >> 4:,}")
