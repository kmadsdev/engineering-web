# Step 1: four cookbooks. Two who meet copy the lines that they don't have yet.
import random

NAMES = ["Alma", "Berit", "Corinna", "Dagny"]

def fresh():
    return {name: {"eggs": "3 eggs", "aspic": "eel in aspic"} for name in NAMES}

def meet(book, other):
    for line in set(book) | set(other):
        if line not in book:
            book[line] = other[line]
        if line not in other:
            other[line] = book[line]

def equal(books):
    return all(books[name] == books["Alma"] for name in NAMES)

if __name__ == "__main__":
    random.seed(5)
    books = fresh()
    books["Alma"]["lemon"] = "add lemon"
    meetings = 0
    while not equal(books):
        a, b = random.sample(NAMES, 2)
        meet(books[a], books[b])
        meetings += 1
        print(f"{meetings}. {a} meets {b}. Lemon:", *[n for n in NAMES if "lemon" in books[n]])

    books["Berit"]["eggs"], books["Dagny"]["eggs"] = "2 eggs", "4 eggs"
    for _ in range(1000):
        a, b = random.sample(NAMES, 2)
        meet(books[a], books[b])
    print("eggs after 1,000 more meetings:", *[books[n]["eggs"] for n in NAMES], sep="  ")
