# The same 65,160 bytes as the sender's own capture shows them, and as the cable carries them. tcpdump judges the checksums.
# Run: python3 offload.py
import os
import re
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import *

DATA, STAMP = bytes(45 * 1448), bytes.fromhex("0101080a0000232800001000")


def unfinished(frame):                                              # what Linux leaves in the field for the card: only the addresses, added up
    size = len(frame) - 34
    check = fold(frame[26:34] + struct.pack("!HH", 6, size))
    return frame[:50] + struct.pack("!H", check) + frame[52:]


def judge(frame):                                                   # right, damaged, or just not finished?
    tcp = frame[34:]
    pseudo = frame[26:34] + struct.pack("!HH", 6, len(tcp))
    if fold(pseudo + tcp) == 0xFFFF:
        return "right"
    return "unfinished, so it says nothing about the data" if tcp[16:18] == struct.pack("!H", fold(pseudo)) else "damaged"


large = unfinished(packet(SERVER, CLIENT, 7001, 1078, 0x10, DATA, STAMP, number=600))
small = [packet(SERVER, CLIENT, 7001 + i * 1448, 1078, 0x10, DATA[:1448], STAMP, number=600 + i) for i in range(45)]
broken, large_broken = (f[:100] + b"\x01" + f[101:] for f in (small[0], large))
with tempfile.TemporaryDirectory() as folder:
    for title, frames in (("captured on the sender", [large]), ("on the cable", small)):
        name = os.path.join(folder, "x.pcap")
        write(name, [(START * 10**6 + 12 * i, f) for i, f in enumerate(frames)])
        text = subprocess.run(["tcpdump", "-nn", "-t", "-vv", "-r", name], capture_output=True, text=True).stdout
        lines = [line.strip() for line in text.splitlines() if "Flags" in line]
        print(f"{title}: {len(frames)} packet{'s' * (len(frames) > 1)}, {sum(map(len, frames)):,} bytes. The first:")
        print("   ", re.sub(r", options.*?\]", "", lines[0]))
for name, frame in (("large packet", large), ("first small one", small[0]), ("small one with a flipped bit", broken), ("large one with a flipped bit", large_broken)):
    print(f"{name}: {judge(frame)}")
