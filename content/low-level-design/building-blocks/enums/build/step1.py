# Step 1: the list is a dictionary, and the shop's rule ends with else.
NAMES = {1: "CREATED", 2: "PAID", 3: "FAILED", 4: "REFUNDED", 5: "EXPIRED"}      # last year's list

def ansel(number):
    name = NAMES.get(number)
    if name == "CREATED":
        return "wait"
    if name in ("FAILED", "REFUNDED", "EXPIRED"):
        return "keep the board"
    else:                                       # what's left must be PAID
        return "HAND OUT the board"

if __name__ == "__main__":
    for number in (2, 4, 6):
        print(number, NAMES.get(number), "->", ansel(number))
