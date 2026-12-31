# Exercise 1: the drawer gives out photos. Same class as step 4, one line changed.
import step4

class DateRange(step4.DateRange):
    def dates(self):
        return list(super().dates())    # a new list with the same two days

visit = DateRange(10, 14)
visit.dates().sort(reverse=True)
visit.dates()[1] = 8
print("after a sort and a write from outside:", visit.dates())
assert visit.dates() == [10, 14]
