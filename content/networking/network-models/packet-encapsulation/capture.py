# Writes the request and its VXLAN version into a capture file and lets tcpdump judge the checksums.
# Run: python3 capture.py          (needs tcpdump, but no root: it only reads a file)
import os
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step5 import *

*_, (_, last) = travel(FRAME)                       # the frame behind router 14
outer = ethernet(vxlan(last), "00005e005342", "00005e005341")
with tempfile.TemporaryDirectory() as folder:
    name = os.path.join(folder, "frames.pcap")
    with open(name, "wb") as file:
        file.write(struct.pack("!IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
        for frame in (FRAME[:-4], outer):           # a capture has no CRC
            file.write(struct.pack("!IIII", 0, 0, len(frame), len(frame)) + frame)
    text = subprocess.run(["tcpdump", "-e", "-nn", "-vv", "-t", "-r", name], capture_output=True, text=True).stdout
if "hex" in sys.argv:
    print(f"The VXLAN frame without its CRC, {len(outer)} bytes")
    dump(outer)
else:
    print(text.replace("\t", "    ").rstrip())
