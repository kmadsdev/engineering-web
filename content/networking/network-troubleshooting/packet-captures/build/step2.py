# Step 2: read a capture file and print one line per packet. Broken files are refused with a reason.
# Run: python3 step2.py          or with a file: python3 step2.py server.pcap
import sys
from step1 import *

KINDS = {0xA1B2C3D4: 1, 0xA1B23C4D: 1000}                           # units per microsecond


def read(name):
    with open(name, "rb") as file:
        data = file.read()
    if data[:4] == b"\n\r\r\n":
        raise ValueError("this is pcapng, the newer format")
    order = next((o for o in "<>" if len(data) >= 24 and struct.unpack(o + "I", data[:4])[0] in KINDS), None)
    if order is None:
        raise ValueError("not a capture file")
    magic, major, _, _, _, snap, link = struct.unpack(order + "IHHIIII", data[:24])
    if major != 2 or link & 0xFFFF != 1:
        raise ValueError(f"version {major}, link type {link & 0xFFFF}: this reader knows 2 and Ethernet (1)")
    at, records = 24, []
    while at < len(data):
        if at + 16 > len(data):
            raise ValueError(f"the file ends inside the line of packet {len(records) + 1}")
        seconds, part, kept, length = struct.unpack(order + "IIII", data[at:at + 16])
        if kept > length or kept > 262144:
            raise ValueError(f"packet {len(records) + 1} claims {kept} kept bytes of {length}")
        if at + 16 + kept > len(data):
            raise ValueError(f"the file ends inside packet {len(records) + 1}")
        records.append((seconds * 10**6 + part // KINDS[magic], data[at + 16:at + 16 + kept], length))
        at += 16 + kept
    return records


def parse(frame):                                                   # what the headers say, or None
    if len(frame) < 54 or frame[12:15] != b"\x08\x00\x45" or frame[23] != 6:
        return None
    total, number = struct.unpack("!HH", frame[16:20])
    source, to, seq, ack, offset, flags, window = struct.unpack("!HHIIBBH", frame[34:50])
    header = 14 + 20 + (offset >> 4) * 4
    if offset >> 4 < 5 or 14 + total < header:
        return None
    return dict(source=source, to=to, seq=seq, ack=ack, flags=flags, window=window, number=number,
                length=14 + total - header, options=frame[54:header], header=header, data=frame[header:14 + total])


def name_flags(flags):
    return "".join(letter for bit, letter in ((2, "S"), (1, "F"), (4, "R"), (8, "P"), (16, ".")) if flags & bit)


def show(records):
    for count, (time, frame, length) in enumerate(records, 1):
        p = parse(frame)
        text = "not plain IPv4 with TCP" if p is None else (
            f"{p['source']} > {p['to']} [{name_flags(p['flags'])}] seq {p['seq']} ack {p['ack']} length {p['length']}")
        cut = "" if len(frame) == length else f"   ({len(frame)} of {length} bytes kept)"
        print(f"{count:3}  {(time % 60_000_000) / 1e6:9.6f}  {text}{cut}")


if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            show(read(sys.argv[1]))
        else:
            with tempfile.TemporaryDirectory() as folder:
                name = os.path.join(folder, "one.pcap")
                for snap in (262144, 60):
                    write(name, [(START * 10**6 + 250000, SYN)], snap)
                    show(read(name))
                whole = open(name, "rb").read()
                for title, data in (("a cut file", whole[:70]), ("a text", b"GET / HTTP/1.1\r\n" * 3)):
                    open(name, "wb").write(data)
                    try:
                        show(read(name))
                    except ValueError as problem:
                        print(f"{title}: {problem}")
    except (OSError, ValueError) as problem:
        sys.exit(f"can't read it: {problem}")
