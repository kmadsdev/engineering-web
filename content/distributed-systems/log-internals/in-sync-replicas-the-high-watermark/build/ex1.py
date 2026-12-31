# Exercise 1: five books. What does the board say with everybody on the list, and what without the slowest one?
ends = {"B1": 106, "B2": 105, "B3": 101, "B4": 106, "B5": 98}      # the next free line of each, B1 leads
def board(on_list):
    return min(ends[name] for name in on_list)
print("all five:  ", board(ends))
print("without B5:", board([name for name in ends if name != "B5"]))
print("B1 and B4: ", board(["B1", "B4"]))
