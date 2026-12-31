# Step 4: one method for one wish. Both days arrive together, and the rule is asked once.
class DateRange:
    def __init__(self, start, end):
        self.__days = [0, 0]
        self.move(start, end)

    def dates(self):
        return self.__days              # the page itself, not a copy

    def move(self, start, end):
        if start > end:
            raise ValueError(f"{start} to {end}: leaves before arriving")
        self.__days[0] = start
        self.__days[1] = end

if __name__ == "__main__":
    visit = DateRange(10, 14)
    visit.move(6, 8)
    print("after move(6, 8):", visit.dates())
    try:
        visit.move(10, 8)
    except ValueError as refusal:
        print("refused:", refusal, "| still", visit.dates())
    visit.dates().sort(reverse=True)    # somebody wants the latest day on top
    print("after a stranger's sort:", visit.dates())
