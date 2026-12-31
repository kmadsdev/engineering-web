# Exercise 3: shut what can be shut in Python, and see what stays open.
import pickle, step5

class DateRange(step5.DateRange):
    def __init_subclass__(cls):
        raise TypeError("a DateRange has no heirs")

    def __reduce__(self):                   # a copy is made by the constructor, so it meets the rule
        return DateRange, (self.start, self.end)

def attempt(title, attack):
    try:
        print(f"{title:14} BROKEN: {attack().dates()}")
    except (TypeError, ValueError) as refusal:
        print(f"{title:14} refused: {refusal}")

def subclass():
    class Liar(DateRange):
        def dates(self): return [10, 8]
    return Liar(10, 14)
def forged_copy():
    return pickle.loads(pickle.dumps(DateRange(10, 14), 2).replace(b"K\x0e", b"K\x08"))
def strangers_bytes():                      # written by hand: make an empty object, then fill in its fields
    return pickle.loads(b"\x80\x02c" + DateRange.__module__.encode() + b"\nDateRange\n)\x81"
                        b"}(X\x05\x00\x00\x00startK\x0aX\x03\x00\x00\x00endK\x08ub.")
def real_name():
    visit = DateRange(10, 14)
    object.__setattr__(visit, "end", 8)
    return visit

assert pickle.loads(pickle.dumps(DateRange(10, 14))).dates() == [10, 14]
attempt("subclass", subclass)
attempt("forged copy", forged_copy)
attempt("own bytes", strangers_bytes)
attempt("the real name", real_name)
