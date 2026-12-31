# Step 2: a real time server and a real client. 48 bytes there, 48 bytes back.
import socket, struct, threading, time

ERA = 2_208_988_800                                   # seconds from 1900 (NTP) to 1970 (Unix)
FORMAT = "!BBbbII4s8I"                                # 4 single bytes, 3 fields of 4 bytes, 4 times of 8 bytes

def to_ntp(t):   return int(t) + ERA, int(t % 1 * 2**32)
def to_unix(s, f): return s - ERA + f / 2**32

def serve(ahead, up=0.0, there=0.0, down=0.0):        # a server whose clock is `ahead` seconds ahead of this computer
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 0))
    def run():
        while True:
            request, client = sock.recvfrom(512)
            time.sleep(up)                            # the way uphill
            t2 = time.time() + ahead
            time.sleep(there)
            t3 = time.time() + ahead
            origin = struct.unpack(FORMAT, request)[-2:]   # the client's T1 goes back unchanged
            answer = struct.pack(FORMAT, 0x24, 2, 6, -20, 0, 0, b"TOWN", *to_ntp(t2), *origin, *to_ntp(t2), *to_ntp(t3))
            time.sleep(down)                          # the way downhill
            sock.sendto(answer, client)
    threading.Thread(target=run, daemon=True).start()
    return sock.getsockname()[1]                      # the port that the system chose

def ask(port, clock=time.time):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(5)
    sock.connect(("127.0.0.1", port))
    t1 = clock()
    sock.send(struct.pack(FORMAT, 0x23, 0, 0, 0, 0, 0, b"", 0, 0, 0, 0, 0, 0, *to_ntp(t1)))
    fields = struct.unpack(FORMAT, sock.recv(512))
    t4 = clock()
    if fields[9:11] != to_ntp(t1): raise ValueError("this isn't the answer to my question")
    t2, t3 = to_unix(*fields[11:13]), to_unix(*fields[13:15])
    return ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)     # offset, delay

if __name__ == "__main__":
    offset, delay = ask(serve(ahead=1.0))
    print(f"the client is {offset:.2f} s behind the server")
    print("the way there and back took less than 0.02 s:", delay < 0.02)
