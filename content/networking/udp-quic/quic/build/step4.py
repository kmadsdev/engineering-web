# Step 4, break it: somebody asks for a photo of 360 sheets and writes a victim's address on the question.
# Run: python3 step4.py          python3 step4.py nolimit
# On your own computer nobody can forge an address. So the question leaves through the victim's own socket:
# for the server that looks the same.
import socket, sys
from step1 import packet, sheet
from step2 import Clock, port
from step3 import FILE, FULL, Server

def attack(limit):
    clock, victim, hit = Clock(0), port(), []
    server = Server(clock, 360, lambda path: hit.append(len(victim.recv(2048))), limit)
    question = packet(FILE[0], 1, sheet(0, 0, b"GET photo", True)).ljust(FULL, b"\0")
    clock.send(victim, question, server.sock.getsockname(), server.arrive)
    clock.run()
    return len(question), len(hit), sum(hit)

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["nolimit"]): sys.exit("run it as: python3 step4.py, or python3 step4.py nolimit")
    asked, count, total = attack(limit=not sys.argv[1:])
    print(f"the attacker sent {asked} bytes, the victim got {total} in {count} datagrams: {total / asked:.1f} times as much")
