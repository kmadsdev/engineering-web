"""Step 4: which input should you measure first? Run: python3 first.py"""
from ranges import chain, spread

def doubt(**known):
    *_, (name, machines) = chain(**known)
    return spread(machines)[3]

print(f"nothing measured: the machines are known within a factor of {doubt():.2f}")
left = {name: doubt(**{name: True}) for name in ("users", "opens", "peak", "cpu")}
for name, factor in sorted(left.items(), key=lambda pair: pair[1]):
    print(f"{name + ' measured:':16} {factor:.2f}")
print(f"opens and cpu:   {doubt(opens=True, cpu=True):.2f}")
