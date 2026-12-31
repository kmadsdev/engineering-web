"""How often does a run of many steps fail? Run: python3 retry.py"""
p = 1 / 10_000                                          # one try of one step fails
print("steps   run fails   runs until one is clean   fails with one retry per step")
for n in (100, 1_000, 10_000, 50_000):
    clean = (1 - p) ** n
    print(f"{n:7,}  {1 - clean:8.2%}  {1 / clean:23,.2f}   {1 - (1 - p * p) ** n:.5%}")
