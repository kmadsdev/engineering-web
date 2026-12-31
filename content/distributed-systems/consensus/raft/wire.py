# The messages of the page as the bytes that etcd's raft package 3.7.0 (etcd 3.7) sends.
# Protobuf by hand: each field is a tag byte (number * 8 + kind), then a varint, or a length and bytes.
# Run: python3 wire.py
def varint(n):
    out = b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])

def encode(*fields):
    out = b""
    for number, value in fields:
        kind = 2 if isinstance(value, bytes) else 0
        out += bytes([number << 3 | kind]) + (varint(len(value)) + value if kind else varint(value))
    return out

def show(name, data):
    print(f"{name:12}{len(data):3} bytes  {data.hex(' ')}")

data = b"T1 ana -100.00"
entry = encode((2, 7), (3, 81), (4, data))                          # Term, Index, Data
#              type    to      from    term    logTerm index
ask = encode((1, 5), (2, 2), (3, 3), (4, 9), (5, 7), (6, 81))       # MsgVote, S3 -> S2
yes = encode((1, 6), (2, 3), (3, 2), (4, 9))                        # MsgVoteResp
app = encode((1, 3), (2, 3), (3, 1), (4, 7), (5, 7), (6, 80), (7, entry), (8, 80))   # MsgApp, S1 -> S3
ack = encode((1, 4), (2, 1), (3, 3), (4, 7), (6, 81))               # MsgAppResp
beat = encode((1, 8), (2, 3), (3, 1), (4, 7), (8, 80))              # MsgHeartbeat
hard = encode((1, 7), (2, 1), (3, 80))                              # HardState: term, vote, commit
for name, value in (("Entry", entry), ("HardState", hard), ("MsgVote", ask), ("MsgVoteResp", yes),
                    ("MsgApp", app), ("MsgAppResp", ack), ("MsgHeartbeat", beat)):
    show(name, value)
print("a member ID of etcd, 0x8211f1d0f64f3269, takes", len(varint(0x8211F1D0F64F3269)), "bytes, not 1")
assert (len(entry), len(app), len(ask)) == (20, 12 + 2 + 20 + 2, 12)
