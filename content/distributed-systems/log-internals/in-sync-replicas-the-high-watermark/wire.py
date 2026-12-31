# The two messages with which B1 comes back, byte by byte: Fetch request and response, version 18. Run: python3 wire.py
from struct import pack
from uuid import UUID

TOPIC = UUID("5b1f3c9e-7a42-4d0b-9c35-2f6e8a10d497").bytes

def show(title, parts):
    print(title)
    whole = b"".join(data for data, _ in parts)
    for data, meaning in [(pack(">i", len(whole)), f"length: {len(whole)} bytes follow")] + parts:
        text = data.hex(" ") if len(data) <= 16 else data[:12].hex(" ") + f" ... ({len(data)} bytes)"
        print(f"  {text:<51} {meaning}")
    return whole

client = b"broker-1-fetcher-0"
state = pack(">iq", 1, 4711) + b"\0"
request = [
    (pack(">hh", 1, 18), "Fetch, version 18"),
    (pack(">i", 1), "correlation id 1"),
    (pack(">h", len(client)) + client + b"\0", 'client id "broker-1-fetcher-0"'),
    (pack(">iii", 500, 1, 10 * 1024 * 1024), "wait up to 500 ms for at least 1 byte, at most 10 MiB"),
    (b"\0", "isolation level 0: a follower may see everything"),
    (pack(">ii", 0, 0), "no fetch session yet, start one"),
    (b"\x02" + TOPIC, "1 topic (written as count + 1), its id"),
    (b"\x02" + pack(">i", 0), "1 partition: number 0"),
    (pack(">i", 8), "CURRENT LEADER EPOCH 8: I know that B2 leads"),
    (pack(">q", 106), "FETCH OFFSET 106: I have everything before it"),
    (pack(">i", 7), "LAST FETCHED EPOCH 7: that's where my last record is from"),
    (pack(">q", 0), "my log starts at offset 0"),
    (pack(">i", 1024 * 1024), "at most 1 MiB from this partition"),
    (b"\0\0", "no extra fields for the partition and the topic"),
    (b"\x01\x01", "no partitions to forget, no rack"),
    (b"\x01\x01" + bytes([len(state)]) + state, "1 extra field, tag 1: I'm broker 1, broker epoch 4711"),
]
diverging = pack(">iq", 7, 105) + b"\0"
response = [
    (pack(">i", 1) + b"\0", "correlation id 1"),
    (pack(">ihi", 0, 0, 7001), "no throttling, no error, fetch session 7001"),
    (b"\x02" + TOPIC, "1 topic, its id"),
    (b"\x02" + pack(">ih", 0, 0), "partition 0, no error"),
    (pack(">q", 108), "HIGH WATERMARK 108: everything up to 107 is on all in-sync copies"),
    (pack(">q", 108), "last stable offset 108, for transactions"),
    (pack(">q", 0), "B2's log starts at offset 0"),
    (b"\0", "no list of aborted transactions"),
    (pack(">i", -1), "no better replica to read from"),
    (b"\x01", "0 bytes of records"),
    (b"\x01\0" + bytes([len(diverging)]) + diverging, "1 extra field, tag 0, DIVERGING EPOCH: 7 ends at 105"),
    (b"\0\0", "no more extra fields"),
]
if __name__ == "__main__":
    a = show("B1 -> B2", request)
    b = show("B2 -> B1", response)
    assert a.count(pack(">q", 106)) == 1 and b.count(pack(">iq", 7, 105)) == 1
