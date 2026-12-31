"""Exercise 2: names of servers don't care about capitals. One helper feeds both methods."""
from step4 import report


class Host:
    __slots__ = ("_plain", "_shown")

    def __init__(self, name):
        object.__setattr__(self, "_shown", name)            # what people see
        object.__setattr__(self, "_plain", name.lower())    # what equality sees

    def __setattr__(self, name, value):
        raise AttributeError("a Host doesn't change")

    def __eq__(self, other):
        return self._plain == other._plain if isinstance(other, Host) else NotImplemented

    def __hash__(self):
        return hash(self._plain)

    def __repr__(self):
        return self._shown


report("Host", [Host("db1"), Host("DB1"), Host("db2")])
print(len({Host("db1"), Host("DB1"), Host("Db1"), Host("db2")}), "different servers")
