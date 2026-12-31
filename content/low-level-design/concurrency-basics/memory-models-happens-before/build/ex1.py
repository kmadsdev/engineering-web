# Exercise 1: how many results does the box test have, and which ones? Run: python3 ex1.py
from step2 import BOX, results
from step3 import MODELS

for model in MODELS:
    pairs = sorted({(dict(end)["r1"], dict(end)["r2"]) for end in results(BOX, model)})
    print(f"{model.__name__:11} {len(pairs)} results (flag, jars): {pairs}")
