# Exercise 1: Arden tells only Fenn, because the line to Brook gets repaired. Run: python3 answer1.py
from step2 import PAYS, Net, show

show(Net(pays=[p for p in PAYS if p != ("Arden", "Brook")]).claim("Arden"), "Salt Bay, told to Fenn only")
