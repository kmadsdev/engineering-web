# The bytes of the messages on the page. Run: python3 bytes.py request (or answer, pieces, upgrade)
import base64, hashlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import picture
from step3 import in_pieces
from step4 import ANA

def dump(data):
    for i in range(0, len(data), 16):
        row = data[i:i + 16]
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in row)
        print(f"{i:04x}  {row.hex(' '):47}  {text}")
    print(len(data), "bytes")

what = sys.argv[1] if len(sys.argv) > 1 else "request"
if what == "request":
    dump(ANA)
elif what == "answer":
    dump(picture("/photos/42"))
elif what == "pieces":
    dump(in_pieces([b"Dear diary, ", b"today I saw a cat."]))
else:                                           # RFC 6455, section 1.3
    key = "dGhlIHNhbXBsZSBub25jZQ=="
    digest = hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()
    print("Sec-WebSocket-Accept:", base64.b64encode(digest).decode())
