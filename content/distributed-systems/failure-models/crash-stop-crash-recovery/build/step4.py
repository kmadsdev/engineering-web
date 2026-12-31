# Step 4: the pen stops in the middle of a line. A check mark at its end tells whole lines from half ones.
import re, zlib

SAFE = b"term=8 vote=S2"                       # flushed, and said
NEXT = b"term=10 vote=S1"                      # the power goes while this line is written

def plain(line):
    return line
def marked(line):
    return line + b" %08x" % zlib.crc32(line)

def read_plain(line):
    return line
def read_marked(line):
    text, _, mark = line.rpartition(b" ")
    return text if mark == b"%08x" % zlib.crc32(text) else b""

def restart(book, read):                       # the last line that says something counts
    term, vote = 0, None
    for line in book.split(b"\n"):
        found = re.match(rb"term=(\d+)(?: vote=(\w+))?", read(line))
        if found:
            term, vote = int(found[1]), found[2]
    return term, vote

def says_yes(state, term, who):                # Raft's rule: no old term, and one vote per term
    return term > state[0] or (term == state[0] and state[1] in (None, who))

def cuts(write, read):
    broken = []
    for n in range(len(write(NEXT)) + 1):      # n bytes of the new line reached the disk
        state = restart(write(SAFE) + b"\n" + write(NEXT)[:n], read)
        if says_yes(state, 8, b"S5"):
            broken.append(f"  cut after {n:2} bytes: S3 reads term {state[0]}, and gives term 8 away again")
        elif state[1] not in (None, b"S1", b"S2"):
            broken.append(f"  cut after {n:2} bytes: S3 reads a vote for '{state[1].decode()}', whom nobody knows")
    return n + 1, broken

if __name__ == "__main__":
    for name, write, read in (("without a check mark", plain, read_plain), ("with a check mark", marked, read_marked)):
        n, broken = cuts(write, read)
        print(f"{name}: {len(broken)} of {n} cuts are misread")
        print("".join(line + "\n" for line in broken), end="")
    assert not broken
