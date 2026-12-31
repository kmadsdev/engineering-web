# The download of the page: which packet goes out when, and which ones get lost. Used by step 3, nothing to run here.
# The order after a loss is written down by hand after the rules of TCP. No real TCP runs here.
from step1 import *

WAY, WORK, GAP = 100_000, 120_000, 12                               # microseconds: one way, server's work, one packet on the cable
SIZE, COUNT = 1448, 40                                              # 40 pieces, like the 40 cans
C0, S0 = 1000, 7000                                                 # first sequence numbers
REQUEST = b"GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\nCookie: session=7f3a91\r\n\r\n"
HEAD = b"HTTP/1.1 200 OK\r\nContent-Type: image/jpeg\r\nContent-Length: %d\r\n\r\n"
HEAD %= SIZE * COUNT - len(HEAD % 57000)
ANSWER = HEAD + bytes(i * 37 % 251 for i in range(SIZE * COUNT - len(HEAD)))


def download(lost=(12, 31), there=WAY, back=WAY):
    """All packets as (who, sent at, frame, lost). Times in microseconds."""
    log, ids, seen = [], {"client": 100, "server": 500}, {"client": 0, "server": 0}

    def send(who, time, seq, ack, flags, data=b"", options=b"", gone=False):
        ids[who] += 1
        mine = 4096 + time // 1000 if who == "client" else 9000 + time // 1000
        if flags & 2:
            options = bytes.fromhex("020405b40402080a") + struct.pack("!II", mine, seen[who]) + bytes.fromhex("01030307")
        else:
            options = b"\x01\x01\x08\x0a" + struct.pack("!II", mine, seen[who]) + options
        ends = (CLIENT, SERVER) if who == "client" else (SERVER, CLIENT)
        log.append((who, time, packet(*ends, seq, ack, flags, data, options, 64240 if flags & 2 else 502, ids[who]), gone))
        if not gone:
            seen["server" if who == "client" else "client"] = mine
        return time + (there if who == "client" else back)

    def piece(n, time):                                             # piece n goes out. Its first copy may get lost
        gone = n in lost and n not in tried
        tried.add(n)
        start = SIZE * (n - 1)
        arrives = send("server", time, S0 + 1 + start, C0 + 1 + len(REQUEST), 0x18 if n == COUNT else 0x10,
                       ANSWER[start:start + SIZE], gone=gone)
        return None if gone else (arrives, n)

    def receipts(arrivals):                                         # the client confirms: every second piece, or each one behind a gap
        answers = []
        for time, n in arrivals:
            have.add(n)
            first = next(i for i in range(1, COUNT + 2) if i not in have)
            islands, i = [], first
            while i <= COUNT:
                if i in have:
                    j = i
                    while j in have:
                        j += 1
                    islands.append((i, j))
                    i = j
                i += 1
            if not islands and n % 2 and n != COUNT:
                continue
            islands.sort(key=lambda island: not island[0] <= n < island[1])
            edges = b"".join(struct.pack("!II", *(S0 + 1 + SIZE * (e - 1) for e in island)) for island in islands[:3])
            option = b"\x01\x01\x05" + bytes([2 + len(edges)]) + edges if edges else b""
            answers.append(send("client", time + 2, C0 + 1 + len(REQUEST), S0 + 1 + SIZE * (first - 1), 0x10, options=option))
        return answers

    def flight(plan):                                               # plan: (time, pieces that this moment allows)
        free, arrivals = 0, []
        for time, pieces in plan:
            for n in pieces:
                free = max(free + GAP, time)
                arrivals.append(piece(n, free))
        return receipts([a for a in arrivals if a])

    tried, have = set(), set()
    time = send("client", 0, C0, 0, 0x02)
    time = send("server", time, S0, C0 + 1, 0x12)
    send("client", time + 10, C0 + 1, S0 + 1, 0x10)
    time = send("client", time + 50, C0 + 1, S0 + 1, 0x18, REQUEST)
    send("server", time + 20, S0 + 1, C0 + 1 + len(REQUEST), 0x10)
    acks = flight([(time + WORK, range(1, 11))])
    acks = flight([(t, range(11 + 4 * i, 15 + 4 * i)) for i, t in enumerate(acks)])
    if lost == (12, 31):                                            # 3 new pieces, 1, the repeat of 12, then 0.7 per receipt
        order = [(31, 32, 33), (34,), (12,), (35,), (36,), (), (37,), (38,), (), (39,), (40,)]
        acks = flight(list(zip(acks, order)))
        flight([(acks[2], (31,))])                                  # the third receipt that skips 31 brings its repeat
    else:
        flight([(t, range(31 + 4 * i, min(35 + 4 * i, 41))) for i, t in enumerate(acks[:3])])
    return log
