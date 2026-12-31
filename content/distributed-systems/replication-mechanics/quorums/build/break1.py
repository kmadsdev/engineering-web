# Break it: new glass cases. A new copy is empty, answers at once, and counts like any other.
from itertools import combinations
from step2 import Copy

def new(name):
    return Copy(name, 0, "nothing here")

def show(title, copies):
    print(title)
    for pair in combinations(copies, 2):
        number, words = max(c.see(0) for c in pair)
        verdict = "" if number == 8 else "   <-- wrong"
        print("   ", " + ".join(f"{c.name}({c.see(0)[0] or '-'})" for c in pair), "->", words + verdict)

A, B, C = Copy("A", 8, "18:00"), Copy("B", 8, "18:00"), Copy("C", 8, "18:00")
C_old = Copy("C", 7, "17:00")
show("Two of three replaced by empty ones", [A, new("X"), new("Y")])
show("One replaced, the note was on all three", [A, new("X"), C])
show("One replaced, the note was on A and B only", [A, new("X"), C_old])
show("The same, but X was filled from C", [A, Copy("X", *C_old.see(0)), C_old])
show("The same, but X got the higher of A and C", [A, Copy("X", *max(A.see(0), C_old.see(0))), C_old])
