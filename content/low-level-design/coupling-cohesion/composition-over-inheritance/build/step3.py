# Step 3: a part is exchanged while the program runs.
from step2 import Figure, Fly, Swim

def take(figure, ability):
    if not figure.can(ability):
        raise ValueError(f"{figure.name} has no part for {ability}")
    return figure.parts.pop(ability)

if __name__ == "__main__":
    toy = Figure("rubber duck", Swim())
    print("bought:     ", toy.do("fly"))
    toy.add(Fly("with a propeller"))
    print("one part in:", toy.do("fly"))
    old = take(toy, "fly")
    toy.add(Fly("with paper wings"))
    print("exchanged:  ", toy.do("fly"))
    print("same object, same name:", toy.name, "- the old part flew", old.how)
    try:
        toy.add(Fly())
    except ValueError as error:
        print("refused:    ", error)
