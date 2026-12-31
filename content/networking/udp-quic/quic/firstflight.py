# How large may the server's certificates be before the three-times limit costs a round trip?
# Run: python3 firstflight.py          python3 firstflight.py 1350        (size of the datagrams)
# All sizes in bytes. Connection IDs of 8 bytes, a round trip of 200 ms, no loss.
import sys
FULL, SEAL, TRIP = 1200, 16, 200
INITIAL = 1 + 4 + 1 + 8 + 1 + 8 + 1 + 2 + 2            # first byte, version, two IDs with lengths, token length, length, number
HANDSHAKE = INITIAL - 1                                # the same without the token length
CRYPTO = 1 + 2 + 2                                     # type, offset, length
FIXED = 90 + 100 + 79 + 36                             # ServerHello, settings, proof with an elliptic key, Finished

def rounds(chain, hello=1, window=12_000):
    """Round trips until the first byte of the answer. hello = datagrams in the client's first flight."""
    server_hello = 90 + (1088 if hello == 2 else 0)    # with X25519MLKEM768 the server's share is 1,088 bytes larger
    rest = chain + FIXED - 90                          # what travels in Handshake packets
    budget, sent, trips = 3 * FULL * hello, 0, 2       # one round trip for the handshake, one for the question
    room = FULL - (INITIAL + SEAL + 5 + CRYPTO + server_hello)              # rest of the first datagram, ACK frame = 5
    if room < 0: rest, room = rest - room + INITIAL + SEAL + CRYPTO, 0      # the ServerHello needs a second packet
    limit = min(budget, window)
    while True:
        while rest > 0 and sent + FULL <= limit:
            rest -= max(0, room - HANDSHAKE - SEAL - CRYPTO); sent += FULL; room = FULL
        if rest <= 0: return trips
        # The client's answer uses the Handshake keys, and with that it proves its address. Then only the window counts.
        trips, limit, window = trips + 1, sent + window + sent, window + sent

def largest(trips, hello):                             # the largest chain that needs no more than this
    size = 0
    while rounds(size + 1, hello) <= trips: size += 1
    return size

if __name__ == "__main__":
    if sys.argv[1:]:
        if len(sys.argv) > 2 or sys.argv[1] not in map(str, range(1200, 1453)): sys.exit("give one size from 1200 to 1452")
        FULL = int(sys.argv[1])
    print("chain of certificates   client sends 1 datagram   client sends 2")
    for chain in (1000, 2500, 3000, 4000, 6000, 8000):
        print(f"{chain:14,} bytes   {rounds(chain) * TRIP:14} ms   {rounds(chain, 2) * TRIP:14} ms")
    one, two = largest(2, 1), largest(2, 2)
    print(f"largest chain without an extra round trip: {one:,} and {two:,} bytes")
    inside = FULL - HANDSHAKE - SEAL - CRYPTO          # by hand: two full datagrams and the rest of the first
    assert one == 2 * inside + (FULL - (INITIAL + SEAL + 5 + CRYPTO + 90) - HANDSHAKE - SEAL - CRYPTO) - (100 + 79 + 36)
