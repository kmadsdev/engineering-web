# Step 1: a card with 64 places is one whole number
NAMES = "Ada Bela Caio Davi Elis Flora Gil Hugo Ines Joana Kofi Lena Milo Nina Otto Pia".split()

def add(card, place):    return card | (1 << place)
def remove(card, place): return card & ~(1 << place)
def has(card, place):    return (card >> place) & 1 == 1

def punch(*places):
    card = 0
    for place in places:
        card = add(card, place)
    return card

active = punch(1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 14)
brazil = punch(0, 2, 3, 4, 5, 7, 9, 10, 13)
paused = punch(3, 9)

if __name__ == "__main__":
    both = active & brazil
    result = both & ~paused
    for name, card in [("active", active), ("brazil", brazil), ("both", both), ("paused", paused), ("result", result)]:
        print(f"{name:7}{card:016b}  {card}")
    print("Hugo writes back:", has(result, 7), " Joana:", has(result, 9))
    assert remove(both, 9) == result == 180
