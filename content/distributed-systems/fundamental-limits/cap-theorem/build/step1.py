# Step 1: every possible office, tried out. Two copies, "harbor" and "island", and no message gets through.
# World 0: nobody buys. World 1: somebody buys in the harbor. In both, a customer then asks on the island.
WRITER = ["says done", "is silent"]             # what the harbor may do with a purchase it can't pass on
READER = ["says old", "says new", "is silent"]  # what the island may answer while it hears nothing


def world(sale, writer, reader):
    """Is every answer in this world right, and does everybody get one?"""
    confirmed = sale and writer == "says done"
    right = {"says old": not confirmed,         # old is wrong once the purchase was confirmed
             "says new": sale,                  # new is wrong if nobody bought
             "is silent": True}[reader]         # silence is never wrong
    answered = reader != "is silent" and not (sale and writer == "is silent")
    return right, answered


both = 0
print("harbor     island     always right  always an answer")
for writer in WRITER:
    for reader in READER:                       # one rule for both worlds: the island can't tell them apart
        worlds = [world(sale, writer, reader) for sale in (False, True)]
        right, answered = (all(column) for column in zip(*worlds))
        both += right and answered
        print(f"{writer:10} {reader:10} {'yes' if right else 'NO':13} {'yes' if answered else 'NO'}")
print(f"rules that manage both: {both} of {len(WRITER) * len(READER)}")
assert both == 0
