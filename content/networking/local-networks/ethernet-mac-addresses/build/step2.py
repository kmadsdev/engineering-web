# Step 2: a real frame, with filling and check value. Run: python3 step2.py, or python3 step2.py damage
import sys
from step1 import STATIONS, EVERYBODY

def mac(text):
    parts = text.split(":")
    if len(parts) != 6 or any(len(p) != 2 for p in parts):
        raise ValueError(f"not a MAC address: {text!r}")
    return bytes.fromhex("".join(parts))

def crc32(data):
    rest = 0xFFFFFFFF
    for byte in data:
        rest ^= byte
        for _ in range(8):
            rest = rest >> 1 ^ (0xEDB88320 if rest & 1 else 0)
    return rest ^ 0xFFFFFFFF

def build(to, sender, kind, data):
    if len(data) > 1500:
        raise ValueError(f"{len(data)} bytes don't fit, 1500 is the limit")
    body = mac(to) + mac(sender) + kind.to_bytes(2, "big") + data.ljust(46, b"\0")
    return body + crc32(body).to_bytes(4, "little")

def read(frame):
    if not 64 <= len(frame) <= 1518:
        raise ValueError(f"length {len(frame)}")
    if crc32(frame[:-4]).to_bytes(4, "little") != frame[-4:]:
        raise ValueError("check value doesn't fit")
    return frame[0:6].hex(":"), frame[6:12].hex(":"), int.from_bytes(frame[12:14], "big"), frame[14:-4]

if __name__ == "__main__":
    frame = build(STATIONS["printer"], STATIONS["laptop"], 0x88B5, b"print page 1")   # 0x88b5: free for experiments
    if sys.argv[1:] == ["damage"]:
        frame = frame[:20] + bytes([frame[20] ^ 0b00000100]) + frame[21:]
    print(len(frame), "bytes:", frame.hex(" ", 2))
    try:
        to, sender, kind, data = read(frame)
        print(f"to {to}, from {sender}, type {kind:04x}, {len(data)} bytes, text {data.rstrip(bytes(1))}")
    except ValueError as why:
        print("thrown away:", why)
