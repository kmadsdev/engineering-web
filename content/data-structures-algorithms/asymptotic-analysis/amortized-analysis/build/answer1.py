# answer1.py: 100 appends, first by hand and then by counting
from step2 import JarArray

array = JarArray(3)
for n in range(100):
    array.append(n)
by_hand = 100 + (1 + 2 + 4 + 8 + 16 + 32 + 64)
assert array.stores == by_hand == 227
print("stores", array.stores, "| coins", 3 * 100, "| jar", array.jar, "=", "2 x 100 - 128 + 1")
