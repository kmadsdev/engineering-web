"""Six classes with a mistake each. The checker finds five of them."""
from step4 import report


class Base:                                # shows its fields, and compares nothing yet
    def __init__(self, **fields):
        self.__dict__.update(fields)

    def __setattr__(self, name, value):    # can't be changed, except in number 4
        raise AttributeError(name)

    def __repr__(self):
        return "/".join(str(value) for value in vars(self).values())


class Server(Base):
    def __eq__(self, other):
        return isinstance(other, Server) and (self.host, self.port) == (other.host, other.port)

    def __hash__(self):
        return hash((self.host, self.port))


class ReadOnly(Server):                    # a child that adds nothing
    pass


class Encrypted(Server):                   # 1: a child with one more field
    def __eq__(self, other):
        return isinstance(other, Encrypted) and vars(self) == vars(other)

    __hash__ = Server.__hash__


class Price(Base):                         # 2: "equal if closer than 0.01"
    def __eq__(self, other):
        return isinstance(other, Price) and abs(self.euros - other.euros) < 0.01

    def __hash__(self):
        return 1


class Host(Base):                          # 3: the hash sees what __eq__ ignores
    def __eq__(self, other):
        return isinstance(other, Host) and self.name.lower() == other.name.lower()

    def __hash__(self):
        return hash(self.name)


class Open(Server):                        # 4: a field that can change
    __setattr__ = object.__setattr__


class Narrow:                              # 4 again, with its field in __slots__
    __slots__ = ("host",)

    def __init__(self, host):
        self.host = host

    def __eq__(self, other):
        return isinstance(other, Narrow) and self.host == other.host

    def __hash__(self):
        return hash(self.host)

    def __repr__(self):
        return self.host


class Trusting(Base):                      # 5: takes for granted what the other one is
    def __eq__(self, other):
        return self.host == other.host

    def __hash__(self):
        return hash(self.host)


class Forgetful(Base):                     # 6: forgot the port, in both methods
    def __eq__(self, other):
        return isinstance(other, Forgetful) and self.host == other.host

    def __hash__(self):
        return hash(self.host)


if __name__ == "__main__":
    a = dict(host="db1", port=5432)
    report("1 one more field", [ReadOnly(**a), Encrypted(**a, code="k7")])
    report("  it and its parent", [Server(**a), Encrypted(**a, code="k7")])
    report("2 closer than 0.01", [Price(euros=e) for e in (1.000, 1.006, 1.012)])
    report("3 hash sees more", [Host(name="db1"), Host(name="DB1")])
    report("4 a field changes", [Open(**a), Open(host="db1", port=5433)])
    report("  the same in __slots__", [Narrow("db1"), Narrow("db2")])
    report("5 trusts everybody", [Trusting(**a), Trusting(host="db2", port=5432)])
    report("6 forgot the port", [Forgetful(**a), Forgetful(host="db1", port=5433)])
    print("  but db1:5432 == db1:5433 says", Forgetful(**a) == Forgetful(host="db1", port=5433))
