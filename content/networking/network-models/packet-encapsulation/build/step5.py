# Step 5: a VXLAN tunnel around the frame, and a cable that takes 1500 bytes.
# Run: python3 step5.py, or python3 step5.py 1450
from step4 import *

EDGE, HOST = "10.30.0.11", "10.30.0.12"                    # the two ends of the tunnel


def vxlan(frame, network=42):
    inner = frame[:-4]                                     # the old CRC stays behind
    flow = inner[26:38]                                    # both addresses and ports: the same for a whole connection
    source_port = 49152 + zlib.crc32(flow) % 16384
    header = struct.pack("!II", 0x08000000, network << 8)
    udp = struct.pack("!HHHH", source_port, 4789, 16 + len(inner), 0)   # checksum 0 = not used
    return fill(ip(udp + header + inner, EDGE, HOST, protocol=17))


def cable(packet, mtu=1500):                               # never cuts a packet in two
    return "passes" if len(packet) <= mtu else f"DROPPED, {len(packet) - mtu} too many"


if __name__ == "__main__":
    inner_mtu = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    full = min(inner_mtu, 1500)
    ports = {vxlan(crc(ethernet(ip(tcp(b"x" * n)))))[20:22] for n in (1, 44, 1448)}
    assert len(ports) == 1                                 # one connection, one path
    print(f"inner MTU {inner_mtu}")
    for name, size in ("ping", 84), ("handshake", 60), ("the request", 96), ("full packet of the answer", full):
        packet = ip(b"x" * (size - 20))
        outer = vxlan(crc(ethernet(packet)))
        print(f"{name:26}{size:5} inside {len(outer):5} outside  {cable(outer)}")
