# Exercise 3: only two of Elder's three neighbors look into the register. Run: python3 answer3.py
from step5 import lost

THREE = ["Corrie", "Dunmore", "Fenn"]
for careless in THREE:
    careful = [v for v in THREE if v != careless]
    victims = lost("Elder", careful, True)
    print(f"{careless} doesn't check: {len(victims)} of 38 lost, {' and '.join(v for v in careful if v in victims) or 'neither careful one'} among them")
