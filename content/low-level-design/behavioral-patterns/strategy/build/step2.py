# Step 2: another judge, the same Veit. Quirin prefers whatever wins in two of three points.
from step1 import show

def quirin(a, b):
    return (a.color > b.color) + (a.shape > b.shape) + (a.stem > b.stem) >= 2

if __name__ == "__main__":
    show(quirin)
