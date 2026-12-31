# Step 5: a range that exists is a range that's allowed. Nothing writes to it afterwards.
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class DateRange:
    start: int
    end: int

    def __post_init__(self):            # runs right after the two days are filled in
        if type(self.start) is not int or type(self.end) is not int:
            raise TypeError("a day is a whole number")
        if not 1 <= self.start <= self.end <= 31:
            raise ValueError(f"{self.start} to {self.end}: not a visit in March")

    def dates(self):
        return [self.start, self.end]   # a new list for everybody who asks

    def move(self, start, end):
        return DateRange(start, end)    # another range, this one stays

def parse(text):
    """The only way in for text: '6-8' becomes a DateRange, or it's refused here."""
    found = re.fullmatch(r"([0-9]{1,2})-([0-9]{1,2})", text)
    if not found:
        raise ValueError(f"{text!r}: write it like 6-8")
    return DateRange(int(found[1]), int(found[2]))

if __name__ == "__main__":
    visit = parse("10-14")
    visit.dates().sort(reverse=True)
    print("after a stranger's sort:", visit)
    print("move gives a new one:   ", visit.move(6, 8))
    for text in ["10-8", "6 to 8", "", "0-3", "30-32", "6-8-9"]:
        try:
            print(f"{text!r:10} became", parse(text))
        except ValueError as refusal:
            print(f"{text!r:10} refused, {refusal}")
