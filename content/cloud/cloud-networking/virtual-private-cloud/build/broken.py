"""Break it: the same building without the customer's number. Every network becomes number 0."""
import step1
step1.BOOK = {(0, address): floor for (_, address), floor in step1.BOOK.items()}    # a later line overwrites an earlier one
from step2 import building
h = building()                                                                      # the hosts of step 2, without a second look
for host in h.values(): host.desks = {(0, address): name for (_, address), name in host.desks.items()}
print("the book now has", len(step1.BOOK), "entries instead of 4")
print(h["floor 2"].send(0, "10.40.12.7", "10.40.96.15", "our secret recipe"))
