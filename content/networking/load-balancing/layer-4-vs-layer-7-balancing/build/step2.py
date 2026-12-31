# Step 2: yard 3 closes while 12 schools are inside. How does Bogdan choose now?
# Run: python3 step2.py rule (or: signs, notebook, relief)
import sys
from step1 import DATA, SYN, Bus, castle, rule

def main(way):
    signs, book, closing = {}, {}, set()

    def choose(plate):
        if way in ("notebook", "relief") and plate in book:
            return book[plate]                              # seen before: the same yard as last time
        if way == "rule":                                   # divide by the number of open yards
            yard = rule(plate, [y for y in yards if y not in closing])
        else:                                               # four signs stay, only the sign of a closed yard changes
            yard = rule(plate, yards)
            if yard in closing:
                yard = rule((plate - 1) // len(yards) + 1, [y for y in yards if y not in closing])
        book[plate] = yard
        return yard

    gate, yards = castle(choose)
    buses = [Bus(plate, gate.address) for plate in range(1, 13)]
    first = [bus.ride(SYN).split(",")[0] for bus in buses]
    closing.add(yards[2])                                   # four o'clock
    if way == "relief":
        book.clear()                                        # Svea takes over, and nobody gave her the notebook
    second = [bus.ride(DATA) for bus in buses]
    for plate, a, b in zip(range(1, 13), first, second):
        print(f"plate {plate:>2}: {a}, then {b}")
    lost = sum(b.startswith("RST") for b in second)
    print(f"{lost} of 12 connections broken. A new school, plate 15: {Bus(15, gate.address).ride(SYN)}")
    return lost

if __name__ == "__main__":
    ways = {"rule": 9, "signs": 3, "notebook": 0, "relief": 3}
    if len(sys.argv) != 2 or sys.argv[1] not in ways:
        sys.exit("Say how Bogdan chooses: " + ", ".join(ways))
    assert main(sys.argv[1]) == ways[sys.argv[1]]
