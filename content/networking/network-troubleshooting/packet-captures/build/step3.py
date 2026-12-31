# Step 3: one download, written down at both ends, and the two files side by side.
# Run: python3 step3.py          python3 step3.py 60 keeps 60 bytes per packet
#      python3 step3.py files    leaves server.pcap and client.pcap in this folder
import sys
from download import *
from step2 import *


def notebooks(log, ahead=0, there=WAY, back=WAY):                   # what each end sees. The server's clock may be ahead
    server, client = [], []
    for who, time, frame, gone in log:
        here, other, way = (client, server, there) if who == "client" else (server, client, back)
        here.append((time + (ahead if here is server else 0), frame))
        if not gone:
            other.append((time + way + (ahead if other is server else 0), frame))
    base = START * 10**6
    return [sorted(((base + time, frame) for time, frame in book), key=lambda line: line[0]) for book in (server, client)]


def compare(server, client):                                        # match by IP number and sequence number, never by time
    def lines(records, port):
        return {(p["number"], p["seq"]): (time, p) for time, frame, _ in records
                if (p := parse(frame)) and p["source"] == port and p["length"]}
    sent, came = lines(server, 80), lines(client, 80)
    print(f"server: {len(sent)} pieces sent     client: {len(came)} pieces received")
    for key in sorted(sent.keys() - came.keys()):
        time, p = sent[key]
        again = [k for k in sent if k[1] == key[1] and k[0] > key[0]]
        text = "never sent again"
        if again:
            wait = (sent[again[0]][0] - time) / 1000
            text = f"sent again after {wait:.1f} ms as IP number {again[0][0]}, " + ("arrived" if again[0] in came else "lost too")
        print(f"  lost: piece {(p['seq'] - S0 - 1) // SIZE + 1}, IP number {key[0]}, {text}")
    print(f"  only at the client: {len(came.keys() - sent.keys())}")


def both(folder, log, snap=262144, ahead=0, there=WAY, back=WAY):
    names = [os.path.join(folder, n) for n in ("server.pcap", "client.pcap")]
    for name, records in zip(names, notebooks(log, ahead, there, back)):
        write(name, records, snap)
    return names


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "262144"
    if word == "files":
        print("written:", *both(".", download()))
    elif word.isascii() and word.isdigit() and 54 <= int(word) <= 262144:
        with tempfile.TemporaryDirectory() as folder:
            names = both(folder, download(), int(word))
            for name in names:
                print(f"{os.path.basename(name)}: {len(read(name))} packets, {os.path.getsize(name):,} bytes")
            compare(*map(read, names))
    else:
        sys.exit("python3 step3.py, or a number of bytes to keep (54 to 262144), or files")
