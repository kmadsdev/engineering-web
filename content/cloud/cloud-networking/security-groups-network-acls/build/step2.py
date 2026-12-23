# Step 2: the same rules with a notebook. This is a security group.
from step1 import CHECKOUT, IN, ORDERS, OUT, Packet, allowed, reply, syn

class SecurityGroup:
    def __init__(self, into, out):
        self.rules, self.notebook = {"in": into, "out": out}, {}

    def judge(self, way, p, now=0):
        flow = p[:5]                                      # the five numbers
        back = (p.proto, p.dst, p.dport, p.src, p.sport)  # the same flow, seen from the other end
        for line in (flow, back):
            if line in self.notebook:
                self.notebook[line] = now                 # seen again
                return "notebook"
        other = p.src if way == "in" else p.dst
        if p.flag == "SYN" and allowed(self.rules[way], other, p.dport):
            self.notebook[flow] = now
            return "list, new line"
        return None                                       # dropped, and nobody is told

if __name__ == "__main__":
    door = SecurityGroup(IN, OUT)
    print("SYN     in: ", door.judge("in", syn))
    print("SYN-ACK out:", door.judge("out", reply))
    stranger = Packet("tcp", ORDERS, 5432, CHECKOUT, 41823, "SYN-ACK")
    print("a reply that nobody asked for:", door.judge("out", stranger))
    print("notebook:", list(door.notebook))
