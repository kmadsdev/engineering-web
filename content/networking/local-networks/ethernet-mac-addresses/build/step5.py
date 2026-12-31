# Step 5: two switches and too many cables. Run: python3 step5.py 1, or 2, or 3
import sys
from step4 import Switch, build, LAPTOP, EVERYBODY

def passes(cables, limit=8):
    """One broadcast enters switch A. Yields the copies on the cables, and frames per machine, pass by pass."""
    links = list(range(101, 101 + cables))
    a, b = Switch([1, 2] + links), Switch([1, 2] + links)
    frame = build(EVERYBODY, LAPTOP, 0x88B5, b"who has 10.20.0.20?")
    flying = [("B", p) for p in a.receive(1, frame) if p > 100]
    for number in range(1, limit + 1):
        if not flying:
            return
        yield number, len(flying), a.table[LAPTOP][0]
        landed, flying = flying, []
        for side, port in landed:
            switch, other = (b, "A") if side == "B" else (a, "B")
            flying += [(other, p) for p in switch.receive(port, frame) if p > 100]

if __name__ == "__main__":
    cables = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    if not 1 <= cables <= 4:
        sys.exit("1 to 4 cables")
    for number, copies, port in passes(cables):
        place = "its own port 1" if port == 1 else f"cable {port}, which is wrong"
        print(f"pass {number}: {copies:4} copies on the way, switch A believes that the laptop is at {place}")
    print("The broadcast has ended." if cables == 1 else "Stopped by the program. The switches would go on.")
