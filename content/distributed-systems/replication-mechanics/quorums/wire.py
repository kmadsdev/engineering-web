# Cassandra's answer "write timeout" (the envelope, without the frame around it), byte by byte.
# Built from native_protocol_v5.spec, not captured.
import struct

QUORUM, SIMPLE = 0x0004, b"SIMPLE"
text = b"Operation timed out - received only 1 responses."

body = struct.pack(">i", 0x1100)                        # what happened: Write_timeout
body += struct.pack(">H", len(text)) + text             # the same for people
body += struct.pack(">Hii", QUORUM, 1, 2)               # level, yes received, yes needed
body += struct.pack(">H", len(SIMPLE)) + SIMPLE         # an ordinary write
envelope = struct.pack(">BBhBi", 0x85, 0, 7, 0x00, len(body)) + body    # answer in v5, no flags, stream 7, ERROR

for i in range(0, len(envelope), 16):
    part = envelope[i:i + 16]
    print(f"{i:04x}  {part.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in part)}")

at = 9 + 4 + 2 + len(text)
level, received, needed = struct.unpack(">Hii", envelope[at:at + 10])
print(f"bytes {at} to {at + 9}: level {level}, received {received}, needed {needed}")
