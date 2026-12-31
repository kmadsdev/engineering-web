# The same count without recursion: the open work lies in a list of our own. python3 step4.py
from step1 import ZOO
from step3 import chain, works

def count_loop(place):
    todo, total, longest = [place], 0, 1
    while todo:
        longest = max(longest, len(todo))
        place = todo.pop()              # take the one that was put there last
        if isinstance(place, int):
            total += place
        else:
            todo.extend(place.values()) # ask them later
    return total, longest

if __name__ == "__main__":
    deep, wide = chain(100_000), {number: 1 for number in range(100_000)}
    print("                  recursive   loop: (animals, longest list)")
    print("the zoo          ", f"{works(ZOO, 30)!s:11}", count_loop(ZOO))
    print("100,000 levels   ", f"{works(deep, 1)!s:11}", count_loop(deep))
    print("100,000 keepers  ", f"{works(wide, 100_000)!s:11}", count_loop(wide))
