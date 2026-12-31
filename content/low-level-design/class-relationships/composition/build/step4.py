# Step 4: thousands of random rows. At the end of each, every part must have been freed exactly once.
import random
from step2 import Yard
from step3 import Order, Shallow

class Forgetful(Order):
    def remove(self, place):                   # wrong: takes the line off the list, frees nothing
        self.lines.pop(place)

def play(kind, seed, steps):
    """One random row. Returns what went wrong and the row, or None."""
    dice, yard, row = random.Random(seed), Yard(), []
    orders, model = {1: kind(yard, 1)}, {1: []}            # model: the same orders as plain lists of values
    born = 1
    def check():
        for number, order in orders.items():
            if order.total() != sum(cents * quantity for cents, quantity in model[number]):
                return f"order {number} was changed by another one"
    try:
        for _ in range(steps):
            number = dice.choice(list(orders))
            order, lines = orders[number], model[number]
            action = dice.choice(("add", "add", "remove", "change", "copy", "move", "destroy"))
            if action in ("remove", "change") and not lines or action == "destroy" and len(orders) == 1:
                continue
            row.append(f"{action} {number}")
            if action == "add":
                cents, quantity = dice.randint(1, 9000), dice.randint(1, 5)
                order.add("thing", cents, quantity); lines.append((cents, quantity))
            elif action == "remove":
                place = dice.randrange(len(lines))
                order.remove(place); del lines[place]
            elif action == "change":
                place, quantity = dice.randrange(len(lines)), dice.randint(1, 5)
                order.change(place, quantity); lines[place] = (lines[place][0], quantity)
            elif action == "destroy":
                order.destroy(); del orders[number], model[number]
            else:
                born += 1
                orders[born] = order.copy(born) if action == "copy" else order.move(born)
                model[born] = list(lines)
                if action == "move":
                    lines.clear()
            if check():
                return check(), row
        row.append("destroy all")
        for order in orders.values():
            order.destroy()
    except LookupError as error:
        return str(error), row
    if yard.parts or set(yard.freed) - {1}:
        return f"{len(yard.parts)} part(s) never freed", row
    return None

if __name__ == "__main__":
    for kind in (Order, Shallow, Forgetful):
        found = [fault for fault in (play(kind, seed, 1 + seed % 30) for seed in range(5000)) if fault]
        print(f"{kind.__name__:9} 5000 rows, {len(found)} with a fault")
        if found:
            what, row = min(found, key=lambda fault: len(fault[1]))
            print(f"{'':9} the shortest: {', '.join(row)}: {what}")
