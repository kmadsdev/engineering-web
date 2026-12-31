"""A map with 8 drawers. It asks two questions: which drawer? And there: which card is equal?"""


def text_hash(text):                       # the rule that Java uses for its strings
    h = 0
    for letter in text:
        h = (31 * h + ord(letter)) % 2**32
    return h


class Endpoint:                            # one database server: its name and its port
    def __init__(self, host, port):
        self.host, self.port = host, port

    def __eq__(self, other):
        if not isinstance(other, Endpoint):
            return NotImplemented          # "I can't say, ask the other one"
        return (self.host, self.port) == (other.host, other.port)

    def __hash__(self):                    # the same two fields as in __eq__
        return 31 * text_hash(self.host) + self.port

    def __repr__(self):
        return f"{self.host}:{self.port}"


class Drawers:
    def __init__(self):
        self.drawers = [[] for _ in range(8)]

    def drawer(self, key):                 # question 1
        return self.drawers[hash(key) % 8]

    def get(self, key):
        for card, value in self.drawer(key):
            if card == key:                # question 2
                return value
        return None

    def put(self, key, value):
        for entry in self.drawer(key):
            if entry[0] == key:
                entry[1] = value
                return
        self.drawer(key).append([key, value])

    def show(self):
        for number, drawer in enumerate(self.drawers):
            for card, value in drawer:
                print(f"  drawer {number}: {card} -> {value}")


if __name__ == "__main__":
    pools = Drawers()
    for host, port in [("db1", 5432), ("db2", 5432), ("db3", 5432)]:
        key = Endpoint(host, port)
        pools.put(key, f"pool of {host}")
        print(f"{key}  hash {hash(key):,}  drawer {hash(key) % 8}")
    pools.show()
    print("asked with a new, equal key:", pools.get(Endpoint("db1", 5432)))
    assert hash(Endpoint("db1", 5432)) == 31 * 99187 + 5432 == 3080229
