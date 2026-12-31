# Step 2: private days and two setters. It looks tidy, and nothing asks for the rule.
class DateRange:
    def __init__(self, start, end):
        self.__days = [start, end]      # two underscores: no name for outsiders

    def dates(self):
        return self.__days

    def set_start(self, day):
        self.__days[0] = day

    def set_end(self, day):
        self.__days[1] = day

if __name__ == "__main__":
    visit = DateRange(10, 14)
    visit.set_end(8)
    print("arrives", visit.dates()[0], "| leaves", visit.dates()[1])
