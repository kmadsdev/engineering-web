# Step 4: the repair. Before a reader answers, two copies have to show what it says.
import sys
from step2 import check
from step3 import Signs, many, story


class Careful(Signs):
    def before_answer(self, who, newest):
        yield ("store", newest)


if __name__ == "__main__":
    if sys.argv[1:] == ["many"]:
        assert many(Careful) == []
    else:
        signs = story(Careful)
        print("\n".join(signs.log))
        print("One order that fits." if check(signs.history)[0] else "NO ORDER FITS.")
