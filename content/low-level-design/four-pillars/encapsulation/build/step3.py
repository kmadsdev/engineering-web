# Step 3: each setter asks for the rule. Now the order of two calls decides.
class DateRange:
    def __init__(self, start, end):
        if start > end:
            raise ValueError(f"{start} to {end}: leaves before arriving")
        self.__days = [start, end]

    def dates(self):
        return self.__days

    def set_start(self, day):
        if day > self.__days[1]:
            raise ValueError(f"{day} to {self.__days[1]}: leaves before arriving")
        self.__days[0] = day

    def set_end(self, day):
        if self.__days[0] > day:
            raise ValueError(f"{self.__days[0]} to {day}: leaves before arriving")
        self.__days[1] = day

if __name__ == "__main__":
    def attempt(words, wish):
        try:
            wish()
            print(f"{words:20s} now {visit.dates()[0]} to {visit.dates()[1]}")
        except ValueError as refusal:
            print(f"{words:20s} refused, {refusal}")
    visit = DateRange(10, 14)
    attempt("first the end, 8", lambda: visit.set_end(8))
    attempt("first the start, 6", lambda: visit.set_start(6))
    attempt("then the end, 8", lambda: visit.set_end(8))
    attempt("later: start, 20", lambda: visit.set_start(20))
