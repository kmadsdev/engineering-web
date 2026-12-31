# Step 4: old and new writer, old and new reader, three ways to go on. The bank has taken back the money of payment 7001.
from step1 import NAMES, ansel
from step2 import strict
from step3 import halle

def guarded(number):
    try:
        return strict(number)
    except ValueError:
        return "CRASH"

def new_reader(old):                            # this year's app: it knows 6, everything else is as before
    return lambda number: "keep the board" if number == 6 else old(number)

WRITER = {"old": 4, "new": 6}                   # last year's server calls it REFUNDED, this year's CHARGED_BACK
READER = {"else": ansel, "stops": guarded, "asks": halle}

if __name__ == "__main__":
    print(" " * 32 + "".join(f"{way:20}" for way in READER).rstrip())
    for writer, number in WRITER.items():
        for age in ("old", "new"):
            apps = [reader if age == "old" else new_reader(reader) for reader in READER.values()]
            print(f"{writer} writer sends {number}, {age} reader  " + "".join(f"{app(number):20}" for app in apps).rstrip())
