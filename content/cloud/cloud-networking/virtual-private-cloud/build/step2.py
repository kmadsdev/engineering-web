"""Step 2: hosts with real UDP sockets. The packet travels inside another packet."""
import socket, struct
from ipaddress import ip_address
from step1 import BAKERY, LAWYERS, BOOK

HOSTS = {}                              # the building: floor -> host

def wrap(network, src, dst, words):     # 8 bytes as in VXLAN, then the guest's own packet
    return struct.pack("!II", 0x08000000, network << 8) + ip_address(src).packed + ip_address(dst).packed + words.encode()

def unwrap(data):
    network = struct.unpack("!II", data[:8])[1] >> 8
    return network, str(ip_address(data[8:12])), str(ip_address(data[12:16])), data[16:].decode()

class Host:
    def __init__(self, floor):
        self.floor, self.desks = floor, {}
        self.wire = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.wire.bind(("127.0.0.1", 0))            # port 0: the system picks a free one
        self.wire.settimeout(2)
        HOSTS[floor] = self
    def send(self, network, src, dst, words):
        floor = BOOK[network, dst]
        self.wire.sendto(wrap(network, src, dst, words), HOSTS[floor].wire.getsockname())
        return HOSTS[floor].receive()
    def receive(self):
        data, sender = self.wire.recvfrom(2048)
        network, src, dst, words = unwrap(data)
        return f"{self.floor}: {self.desks[network, dst]} hears '{words}'"

def building(kind=Host):
    for floor in ("floor 2", "floor 7", "floor 9"): kind(floor)
    HOSTS["floor 2"].desks[BAKERY, "10.40.12.7"] = "Iris"
    HOSTS["floor 7"].desks[BAKERY, "10.40.96.15"] = "Rosa"
    HOSTS["floor 7"].desks[LAWYERS, "10.40.96.15"] = "Mr. Falk"
    HOSTS["floor 9"].desks[LAWYERS, "10.40.12.7"] = "his assistant"
    return HOSTS

if __name__ == "__main__":
    h = building()
    print("on the wire:", wrap(BAKERY, "10.40.12.7", "10.40.96.15", "flour?").hex(" "))
    print(h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"))
    print(h["floor 9"].send(LAWYERS, "10.40.12.7", "10.40.96.15", "the will?"))
