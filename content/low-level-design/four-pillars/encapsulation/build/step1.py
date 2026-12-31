# Step 1: the pencil on a string. Whoever holds the object can write the two days.
class DateRange:
    def __init__(self, start, end):
        self.days = [start, end]        # arrives, leaves: days of March

    def dates(self):
        return self.days

if __name__ == "__main__":
    visit = DateRange(10, 14)           # Aunt Elsbeth
    visit.days[1] = 8                   # Joris begins with the 8. Then the kettle whistles
    print("arrives", visit.dates()[0], "| leaves", visit.dates()[1])
