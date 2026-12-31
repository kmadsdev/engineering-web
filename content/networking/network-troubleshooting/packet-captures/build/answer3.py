# Exercise 3: what of the request is left at which snap length, and a file that may leave the house.
from step3 import *

with tempfile.TemporaryDirectory() as folder:
    log = download()
    for snap in (66, 96, 128, 262144):
        request = next(p for _, f, _ in read(both(folder, log, snap)[1]) if (p := parse(f)) and p["length"] == len(REQUEST))
        print(f"-s {snap:<6} {request['data']!r}")

    names = {}                                                      # one list for both files, or the same host gets two names

    def clean(records):                                             # headers only, addresses replaced
        result = []
        for time, frame, length in records:
            p = parse(frame)
            if p is None:
                continue                                            # what this program doesn't understand stays at home
            head = bytearray(frame[:p["header"]])
            for at in (26, 30):
                old = bytes(head[at:at + 4])
                head[at:at + 4] = bytes([10, 0, 0, names.setdefault(old, len(names) + 1)])
            head[0:12] = bytes(12)
            head[24:26] = head[50:52] = b"\0\0"                     # the old checksums would give the old addresses away
            result.append((time, bytes(head) + bytes(len(frame) - len(head)), length))
        return result
    server, client = map(read, both(folder, log))
    write("server-clean.pcap", [(t, f) for t, f, _ in clean(server[1:])])   # one capture may well start a packet later
    write("client-clean.pcap", [(t, f) for t, f, _ in clean(client)])
    server, client = read("server-clean.pcap"), read("client-clean.pcap")
    assert server[0][1][26:30] == client[1][1][26:30]               # the server has the same new address in both
    compare(server, client)
    text = open("server-clean.pcap", "rb").read() + open("client-clean.pcap", "rb").read()
    print("cookie left:", b"session" in text, "   old addresses left:", bytes([192, 0, 2, 10]) in text or bytes([198, 51, 100, 80]) in text)
