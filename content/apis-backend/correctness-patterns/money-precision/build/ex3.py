# Exercise 3: a credit note is the mirror image of its invoice
from step3 import allocate
def allocate_signed(total, weights):
    parts = allocate(abs(total), weights)
    return parts if total >= 0 else [-p for p in parts]
three = [1, 1, 1]
print("invoice:           ", allocate_signed(1000, three))
print("credit note:       ", allocate_signed(-1000, three))
print("minus sign inside: ", allocate(-1000, three), "<- another child pays the odd cent back")
