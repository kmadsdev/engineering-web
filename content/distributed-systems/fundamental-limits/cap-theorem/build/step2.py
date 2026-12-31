# Step 2: the ferry. An office sells from its own list, and a rule says when it may.
SEATS, SOLD = 40, 37                            # 37 seats are on every list when the cable tears
STORY = [(2, "Maren", "a fisherman"), (5, "Tadeo", "Mrs. Olufsen"), (22, "Maren", "a teacher"),
         (23, "Tadeo", "a cyclist"), (27, "Maren", "a nurse")]          # hours since the cable tore


class Office:
    def __init__(self, name):
        self.name, self.tickets = name, set()   # tickets sold since the cable tore

    def free(self):
        return SEATS - SOLD - len(self.tickets)


def wait(office, hears, offices):               # sell only if everybody can hear it
    return hears == offices


def go_on(office, hears, offices):              # sell from your own list
    return True


def cut(rule, sides):
    """Play the story. Offices on the same side hear each other. Returns the offices and who was sent away."""
    offices = {name: Office(name) for side in sides for name in side}
    refused = []
    for hour, name, customer in STORY:
        side = next(s for s in sides if name in s)
        if offices[name].free() > 0 and rule(offices[name], len(side), len(offices)):
            for other in side:
                offices[other].tickets.add((hour, name, customer))
        else:
            refused.append(customer)
    return offices, refused


def report(rule, sides):
    offices, refused = cut(rule, sides)
    tickets = set().union(*(o.tickets for o in offices.values()))
    total = SOLD + len(tickets)
    print(f"{rule.__name__:14} {total} sold, {len(refused)} sent away, {max(0, total - SEATS)} too many")
    return total, len(refused)


TWO = [["Maren"], ["Tadeo"]]
if __name__ == "__main__":
    assert report(wait, TWO) == (37, 5)
    assert report(go_on, TWO) == (42, 0)
