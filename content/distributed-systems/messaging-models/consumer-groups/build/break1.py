# Break it, 1: thirteen children for twelve streets.
from step1 import STREETS, divide
team = [f"child {i}" for i in range(1, 14)]
owner = divide(team, {})
idle = [m for m in team if m not in owner.values()]
assert len(set(owner.values())) == STREETS
print(f"{len(team)} children, {STREETS} streets, without a street: {', '.join(idle)}")
