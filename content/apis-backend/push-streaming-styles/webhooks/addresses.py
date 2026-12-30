"""Fifteen ways to write an address inside, and two public ones. Run: python3 addresses.py
The operating system reads the text, nothing is sent anywhere."""
import os, socket, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step6 import outside
FORBIDDEN = ("localhost", "127.", "10.", "192.168.", "169.254.", "[::1]")
FORMS = ["127.0.0.1", "0", "127.1", "2130706433", "0x7f000001", "0177.0.0.1", "::ffff:127.0.0.1", "::", "0xa9fea9fe", "100.64.0.1", "fd00::1", "2002:7f00:1::", "64:ff9b::7f00:1", "224.0.0.1", "168.63.129.16", "8.8.8.8", "2606:4700::1111"]
def read(text): return socket.getaddrinfo(text, 80, type=socket.SOCK_STREAM, flags=socket.AI_NUMERICHOST)[0][4][0]
if __name__ == "__main__":
    print(f"{'in the URL':20}{'the system reads':20}{'list of words':16}{'rule of step 6'}")
    for text in FORMS:
        address = read(text)
        words = "stopped" if text.startswith(FORBIDDEN) else "goes through"
        print(f"{text:20}{address:20}{words:16}{'goes through' if outside(address) else 'stopped'}")
    print("The same text, two readers on one computer: 0177.0.0.1 is", read("0177.0.0.1"), "for getaddrinfo and",
          socket.inet_ntoa(socket.inet_aton("0177.0.0.1")), "for inet_aton.")
