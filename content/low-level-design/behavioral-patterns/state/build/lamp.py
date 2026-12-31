# lamp.py: answer to exercise 4. Another machine for the loader of step2.py: a hand dryer, and a table with a mistake.
from step2 import load

GOOD = """
        hand     no_hand  hot
IDLE    BLOW/on  .        .
BLOW    .        IDLE/off COOL/off
COOL    .        IDLE     .
"""
for name, grid in (("good", GOOD), ("one square empty", GOOD.replace("BLOW    .        IDLE/off COOL/off", "BLOW    .        IDLE/off")),
                   ("a state that nobody wrote", GOOD.replace("COOL    .        IDLE     .\n", ""))):
    try:
        print(f"{name}: {len(load(grid))} squares")
    except ValueError as error:
        print(f"{name}: {error}")
