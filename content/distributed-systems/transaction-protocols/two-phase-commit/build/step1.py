# Step 1: two databases, two commits. Ana (shard 3) sends Bruno (shard 7) 100, and the program dies
# between the two. Run: python3 step1.py
def transfer(first, second, dies):
    shard3, shard7 = {"Ana": 500}, {"Bruno": 50}
    for step in (first, second):
        if step == "take":
            shard3["Ana"] -= 100                   # one commit on shard 3
        else:
            shard7["Bruno"] += 100                 # one commit on shard 7
        if dies:
            break                                  # the program is gone, its first commit stays
    return shard3["Ana"], shard7["Bruno"]

for first, second in (("take", "give"), ("give", "take")):
    for dies in (False, True):
        ana, bruno = transfer(first, second, dies)
        print(f"{first} first, {'then it dies' if dies else 'no crash    '}:  Ana {ana}  Bruno {bruno:3}  together {ana + bruno}")
