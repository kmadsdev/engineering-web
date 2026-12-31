"""Break it: a key changes while it lies in the map."""
from step1 import Drawers, Endpoint

pools = Drawers()
key = Endpoint("db1", 5432)
pools.put(key, "first pool")
pools.put(Endpoint("db2", 5432), "pool of db2")

key.port = 5433                            # Ximena dyes her hair, and nobody tells the map
print("after the change, the map looks like this:")
pools.show()


def ask(words, question):
    print(f"{words:<32}{question} opens drawer {hash(question) % 8}: {pools.get(question)}")


ask("1 with the changed key itself", key)
ask("2 with a new, equal key", Endpoint("db1", 5433))
ask("  with the old description", Endpoint("db1", 5432))
found = [value for drawer in pools.drawers for card, value in drawer if card == key]
print(f"{'3 by walking through all':<32}{found}")

print("\nthe program believes the map and opens a second pool:")
if pools.get(key) is None:
    pools.put(key, "second pool")
pools.show()
